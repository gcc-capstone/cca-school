import re

from flask import (Blueprint, abort, current_app, redirect, render_template, request,
                   send_from_directory, url_for)
from flask_login import current_user, login_required
from sqlalchemy import and_, or_
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import selectinload

from ..extensions import db
from ..models.announcement_models import (Announcement, AnnouncementRead, AnnouncementTarget,
                                          Attachment)
from ..models.class_models import ClassStudent, TeacherClass
from ..models.grades import GRADE_LABELS
from ..models.student_models import ParentStudent
from ..models.user_models import User, UserRole

bp = Blueprint("announcements", __name__)


SCHOOL_ROLES = {UserRole.ADMINISTRATOR, UserRole.SUPERADMIN}

# UserRole -> the role names the templates check for
TEMPLATE_ROLES = {
    UserRole.ADMINISTRATOR: "admin",
    UserRole.SUPERADMIN: "admin",
    UserRole.TEACHER: "teacher",
    UserRole.PARENT: "parent",
}


def slugify(text):
    """Turn a title into URL-friendly text: "Picture Day!" -> "picture-day"."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def format_size(num_bytes):
    """Attachment.size is stored in bytes: 253952 -> "248 KB"."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{round(num_bytes / 1024)} KB"
    return f"{num_bytes / (1024 * 1024):.1f} MB"


def audience_label(a):
    """Who the announcement was sent to, as the reader sees it: "Everyone",
    "Grades 6th, 7th", "Math 6", "All of Mr. Rivera's classes"."""
    match a.target:
        case AnnouncementTarget.ALL_SCHOOL:
            return "Everyone"
        case AnnouncementTarget.ALL_TEACHER_CLASSES:
            return f"All of {a.author.full_name}'s classes"
        case AnnouncementTarget.SPECIFIC_CLASS:
            return a.school_class.name if a.school_class else "A class"
        case AnnouncementTarget.SPECIFIC_GRADES:
            labels = [GRADE_LABELS[g.grade] for g in a.grades]
            return ("Grades " if len(labels) > 1 else "Grade ") + ", ".join(labels)
    return ""


def to_card(a):
    """Turn an Announcement into the fields viewAnnouncements.html uses."""
    return {
        "id": a.id,
        "slug": slugify(a.title),
        "title": a.title,
        "event_date": a.event_date,
        "author": a.author.full_name,
        "source": "school" if a.author.role in SCHOOL_ROLES else "teacher",
        "attachments": [
            {"id": att.id, "name": att.name, "kind": att.kind, "size": format_size(att.size),
             "url": url_for("announcements.view_attachment",
                            announcement_id=a.id, attachment_id=att.id)}
            for att in a.attachments
        ],
    }


def to_detail(a):
    """Everything to_card() gives, plus the fields viewAnnouncementCard.html uses."""
    return {
        **to_card(a),
        "posted": a.posted,
        "subject": a.subject,
        "content": a.content,
        "audience": audience_label(a),
    }


# ---- Custom Jinja filter: date(2026, 11, 5) -> "Nov 5, 2026" ----
@bp.app_template_filter("fmt_date")
def fmt_date(value):
    if value is None:
        return ""
    return f"{value:%b} {value.day}, {value.year}"


# ---- Shared by all the pages ----
def get_role():
    """The logged-in user's role, as the templates name it ("admin", "teacher", "parent")."""
    return TEMPLATE_ROLES[current_user.role]


def get_read_ids():
    """Ids of the announcements the logged-in user has already opened."""
    stmt = (db.select(AnnouncementRead.announcement_id)
              .where(AnnouncementRead.user_id == current_user.id))
    return set(db.session.execute(stmt).scalars())


def mark_read(announcement):
    """Record that the logged-in user opened this announcement (once only)."""
    if db.session.get(AnnouncementRead, (current_user.id, announcement.id)) is not None:
        return
    db.session.add(AnnouncementRead(user_id=current_user.id, announcement_id=announcement.id))
    try:
        db.session.commit()
    except IntegrityError:
        # The same page was opened twice at once and the other request saved
        # it first. It's marked read either way.
        db.session.rollback()


def only_visible(stmt, role):
    """Narrow an Announcement query to what the logged-in user may see."""
    if role == "admin":
        # Admins only see announcements sent by the school
        return (stmt.join(Announcement.author)
                    .where(User.role.in_(SCHOOL_ROLES)))

    if role == "parent":
        # Classes any of this parent's children are in
        kids_classes = (db.select(ClassStudent.class_id)
                          .join(ParentStudent, ParentStudent.student_id == ClassStudent.student_id)
                          .where(ParentStudent.parent_id == current_user.id))
        # Teachers of those classes
        kids_teachers = (db.select(TeacherClass.teacher_id)
                           .where(TeacherClass.class_id.in_(kids_classes)))
        return stmt.where(or_(
            Announcement.target == AnnouncementTarget.ALL_SCHOOL,
            and_(Announcement.target == AnnouncementTarget.SPECIFIC_CLASS,
                 Announcement.class_id.in_(kids_classes)),
            and_(Announcement.target == AnnouncementTarget.ALL_TEACHER_CLASSES,
                 Announcement.author_id.in_(kids_teachers)),
            # TODO: Student has no grade yet, so there's no way to tell which
            # grades a parent's children are in. Until there is, every parent
            # sees every grade announcement.
            Announcement.target == AnnouncementTarget.SPECIFIC_GRADES,
        ))

    # TODO: decide what teachers should see; for now, everything.
    return stmt


def visible_announcements(role, limit=None):
    """Every announcement this user may see, newest first."""
    stmt = (db.select(Announcement)
              .options(selectinload(Announcement.author),
                       selectinload(Announcement.attachments))
              .order_by(Announcement.posted.desc(), Announcement.id.desc()))
    stmt = only_visible(stmt, role)
    if limit is not None:
        stmt = stmt.limit(limit)
    return db.session.execute(stmt).scalars().all()


# ---- The list page (most recent announcements) ----
RECENT_LIMIT = 12

@bp.route("/announcements")
@login_required
def view_announcements():
    role = get_role()
    announcements = visible_announcements(role, limit=RECENT_LIMIT)

    return render_template("viewAnnouncements.html",
                           role=role, read_ids=get_read_ids(),
                           announcements=[to_card(a) for a in announcements])


# ---- The "See more" page (every announcement, with search and filters) ----
# Filters come from the URL, e.g. /announcements/all?q=picture&source=school&read=unread
@bp.route("/announcements/all")
@login_required
def view_all_announcements():
    role = get_role()
    read_ids = get_read_ids()

    q = request.args.get("q", "").strip()
    source = request.args.get("source", "all")   # "all", "school" or "teacher"
    read = request.args.get("read", "all")       # "all" or "unread" (parents only)

    cards = [to_card(a) for a in visible_announcements(role)]
    total = len(cards)

    if source in ("school", "teacher"):
        cards = [c for c in cards if c["source"] == source]
    if role == "parent" and read == "unread":
        cards = [c for c in cards if c["id"] not in read_ids]
    if q:
        cards = [c for c in cards if q.lower() in f"{c['title']} {c['author']}".lower()]

    return render_template("viewAllAnnouncements.html",
                           role=role, read_ids=read_ids, announcements=cards, total=total,
                           q=q, source=source, read=read)


# ---- The single-announcement page (clicking a card goes here) ----
# URLs look like /announcements/1/fall-parent-teacher-conferences. The id finds
# the announcement; the title part (the "slug") is only there to be readable.
@bp.route("/announcements/<int:announcement_id>")
@bp.route("/announcements/<int:announcement_id>/<slug>")
@login_required
def view_announcement(announcement_id, slug=None):
    stmt = (db.select(Announcement)
              .where(Announcement.id == announcement_id)
              .options(selectinload(Announcement.author),
                       selectinload(Announcement.attachments),
                       selectinload(Announcement.school_class),
                       selectinload(Announcement.grades)))
    # Same rules as the list pages: an announcement this user can't see is a 404.
    announcement = db.session.execute(only_visible(stmt, get_role())).scalar_one_or_none()
    if announcement is None:
        abort(404)

    # If the title part is missing or out of date (e.g. the title was edited),
    # send the browser to the correct URL so old links keep working.
    correct_slug = slugify(announcement.title)
    if slug != correct_slug:
        return redirect(url_for("announcements.view_announcement",
                                announcement_id=announcement_id, slug=correct_slug), code=301)

    # Only parents see unread dots, so only their reads are recorded.
    if get_role() == "parent":
        mark_read(announcement)

    return render_template("viewAnnouncementCard.html", a=to_detail(announcement))


# ---- An announcement's attached file or image ----
# Uploads live outside static/, so this route is the only way to open them,
# and it uses the same rules as the announcement page: if you can't see the
# announcement, its attachments are a 404 too.
@bp.route("/announcements/<int:announcement_id>/attachments/<int:attachment_id>")
@login_required
def view_attachment(announcement_id, attachment_id):
    stmt = db.select(Announcement.id).where(Announcement.id == announcement_id)
    if db.session.execute(only_visible(stmt, get_role())).scalar_one_or_none() is None:
        abort(404)

    attachment = db.session.get(Attachment, attachment_id)
    if attachment is None or attachment.announcement_id != announcement_id:
        abort(404)

    # Images are shown in the page; every other file is downloaded, under its
    # original name rather than the random name it's stored as.
    response = send_from_directory(current_app.config["UPLOAD_FOLDER"], attachment.file_path,
                                   as_attachment=attachment.kind != "image",
                                   download_name=attachment.name)
    response.headers["X-Content-Type-Options"] = "nosniff"  # don't guess the type from the contents
    response.headers["Cache-Control"] = "private"           # browser may cache it; shared caches may not
    return response
