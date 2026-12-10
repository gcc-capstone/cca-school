import re
from datetime import date
from types import SimpleNamespace

from flask import Blueprint, abort, redirect, render_template, request, url_for

# ---- Uncomment once the models import cleanly (see notes at the bottom) ----
# from flask_login import current_user
# from sqlalchemy.orm import selectinload
# from ..extensions import db
# from ..models.announcement_models import Announcement
# from ..models.user_models import User, UserRole

bp = Blueprint("announcements", __name__)


# ---- Fake data (stand-in until the database is populated) ----
# Shaped like the real models: Announcement.author is a User, User.role
# matches UserRole values, the dates are real `date` objects, and `content`
# is the announcement body (HTML from the rich-text editor).
_OFFICE = SimpleNamespace(id=1, full_name="Pigeon Academy Office", role="Administrator")
_RIVERA = SimpleNamespace(id=2, full_name="Mr. Daniel Rivera", role="Teacher")

FAKE_ANNOUNCEMENTS = [
    SimpleNamespace(
        id=1, title="Fall Parent-Teacher Conferences", author=_OFFICE,
        target="all_school", event_date=date(2026, 11, 5), posted=date(2026, 10, 20),
        content=("<p>Conferences will be held <strong>Thursday, November 5</strong> and Friday, "
                 "November 6. Each family may reserve one 15-minute slot per teacher.</p>"
                 "<p>Sign up with the front office, and let them know if you need an evening "
                 "time or a virtual meeting.</p>")),
    SimpleNamespace(
        id=2, title="6th Grade Science Fair Project Guidelines", author=_RIVERA,
        target="specific_grades", event_date=date(2026, 11, 12), posted=date(2026, 10, 19),
        content=("<p>Students should choose a topic and submit a one-paragraph proposal by "
                 "<strong>Friday, October 30</strong>. Projects will be displayed at the Science "
                 "Fair on November 12.</p><p>The attached rubric explains how projects are graded, "
                 "and the sample poster shows the expected layout.</p>")),
    SimpleNamespace(
        id=3, title="Picture Day", author=_OFFICE,
        target="all_school", event_date=date(2026, 10, 29), posted=date(2026, 10, 18),
        content=("<p>Individual and class photos will be taken during the school day on Thursday. "
                 "Students may wear regular school clothes or spirit wear.</p><p>Order forms are "
                 "due on picture day. Online ordering opens the following Monday.</p>")),
    SimpleNamespace(
        id=4, title="Field Trip to the Riverside Nature Center", author=_RIVERA,
        target="specific_class", event_date=date(2026, 10, 30), posted=date(2026, 10, 17),
        content=("<p>Our class will visit the Riverside Nature Center on <strong>Friday, October "
                 "30</strong>. Buses leave at 8:30 AM and return by 2:45 PM.</p><p>Please send a "
                 "packed lunch and a water bottle, and return the signed permission slip by "
                 "Wednesday.</p>")),
    SimpleNamespace(
        id=5, title="Early Dismissal for Staff Development", author=_OFFICE,
        target="all_school", event_date=date(2026, 11, 6), posted=date(2026, 10, 16),
        content=("<p>All grades will dismiss at <strong>12:30 PM</strong> on Friday, November 6. "
                 "Lunch will be served before dismissal.</p><p>Daycare is available until 5:30 PM. "
                 "Please update your child's transportation plan if needed.</p>")),
]

# Attachments aren't in the models yet; keyed by announcement id until they are.
# "kind" is "file" (listed with a download icon) or "image" (shown as a picture).
FAKE_ATTACHMENTS = {
    1: [{"name": "Conference-Schedule-Fall-2026.pdf", "kind": "file", "size": "248 KB"}],
    2: [{"name": "Science-Fair-Rubric.pdf", "kind": "file", "size": "112 KB"},
        {"name": "Sample-Poster.png", "kind": "image"}],
    3: [{"name": "Picture-Day-Flyer.png", "kind": "image"},
        {"name": "Order-Form.pdf", "kind": "file", "size": "96 KB"}],
    4: [{"name": "Permission-Slip.pdf", "kind": "file", "size": "74 KB"},
        {"name": "Nature-Center-Map.png", "kind": "image"}],
}

# AnnouncementTarget value -> the "Sent to ..." text on the detail page.
# TODO: the models don't link announcements to classes or grades yet, so the
# last three can't name the actual class/grades until they do.
TARGET_LABELS = {
    "all_school": "Everyone",
    "all_teacher_classes": "All of the teacher's classes",
    "specific_class": "A specific class",
    "specific_grades": "Specific grades",
}

SCHOOL_ROLES = {"Administrator", "SuperAdmin"}

# UserRole value -> the role names the template checks for
TEMPLATE_ROLES = {
    "Administrator": "admin",
    "SuperAdmin": "admin",
    "Teacher": "teacher",
    "Parent": "parent",
}


def _role_value(role):
    """Works for both a UserRole enum (real data) and a plain string (fake data)."""
    return getattr(role, "value", role)


def slugify(text):
    """Turn a title into URL-friendly text: "Picture Day!" -> "picture-day"."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def to_card(a):
    """Turn an Announcement into the fields viewAnnouncements.html uses."""
    return {
        "id": a.id,
        "slug": slugify(a.title),
        "title": a.title,
        "event_date": a.event_date,
        "author": a.author.full_name,
        "source": "school" if _role_value(a.author.role) in SCHOOL_ROLES else "teacher",
        "attachments": FAKE_ATTACHMENTS.get(a.id, []),  # TODO: a.attachments once that model exists
    }


def to_detail(a):
    """Everything to_card() gives, plus the fields viewAnnouncementCard.html uses."""
    return {
        **to_card(a),
        "posted": a.posted,
        "content": a.content,
        "audience": TARGET_LABELS.get(_role_value(a.target), ""),
    }


# ---- Custom Jinja filter: date(2026, 11, 5) -> "Nov 5, 2026" ----
@bp.app_template_filter("fmt_date")
def fmt_date(value):
    if value is None:
        return ""
    return f"{value:%b} {value.day}, {value.year}"


# ---- Shared by both list pages ----
def get_role():
    """The logged-in user's role, as the templates name it ("admin", "teacher", "parent")."""
    user_role = "Parent"   # TEMPORARY until login is set up
    # user_role = _role_value(current_user.role)
    return TEMPLATE_ROLES[user_role]


def get_read_ids():
    """Ids of the announcements this parent has already opened."""
    return {4, 5}          # TEMPORARY until read-tracking exists


def visible_announcements(role):
    """Every announcement this user may see, newest first."""
    # ---- Real query (uncomment when the database is ready) ----
    # stmt = (db.select(Announcement)
    #           .options(selectinload(Announcement.author))
    #           .order_by(Announcement.posted.desc(), Announcement.id.desc()))
    # if role == "admin":
    #     # Admins only see announcements sent by the school
    #     stmt = (stmt.join(Announcement.author)
    #                 .where(User.role.in_([UserRole.ADMINISTRATOR, UserRole.SUPERADMIN])))
    # # TODO: for parents, filter by Announcement.target (their kids' classes / grades)
    # return db.session.execute(stmt).scalars().all()

    # ---- Fake version of the query above ----
    announcements = FAKE_ANNOUNCEMENTS
    if role == "admin":
        announcements = [a for a in announcements if _role_value(a.author.role) in SCHOOL_ROLES]
    return sorted(announcements, key=lambda a: (a.posted, a.id), reverse=True)


# ---- The list page (most recent announcements) ----
RECENT_LIMIT = 12

@bp.route("/announcements")
def view_announcements():
    role = get_role()
    # With the real query, add .limit(RECENT_LIMIT) to it instead of slicing here.
    announcements = visible_announcements(role)[:RECENT_LIMIT]

    return render_template("viewAnnouncements.html",
                           role=role, read_ids=get_read_ids(),
                           announcements=[to_card(a) for a in announcements])


# ---- The "See more" page (every announcement, with search and filters) ----
# Filters come from the URL, e.g. /announcements/all?q=picture&source=school&read=unread
@bp.route("/announcements/all")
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
def view_announcement(announcement_id, slug=None):
    # ---- Real query (uncomment when the database is ready) ----
    # announcement = db.get_or_404(Announcement, announcement_id)

    # ---- Fake version of the query above ----
    announcement = next((a for a in FAKE_ANNOUNCEMENTS if a.id == announcement_id), None)
    if announcement is None:
        abort(404)

    # If the title part is missing or out of date (e.g. the title was edited),
    # send the browser to the correct URL so old links keep working.
    correct_slug = slugify(announcement.title)
    if slug != correct_slug:
        return redirect(url_for("announcements.view_announcement",
                                announcement_id=announcement_id, slug=correct_slug), code=301)

    # TODO: check that the logged-in user is allowed to see this announcement
    # TODO: if the user is a parent, mark this announcement as read

    return render_template("viewAnnouncementCard.html", a=to_detail(announcement))


# Notes before switching to the real query:
#   - announcement_models.py and user_models.py use `from extensions import db`;
#     inside the backend package it needs to be `from ..extensions import db`.
#   - announcement_models.py uses `date` without `from datetime import date`.
