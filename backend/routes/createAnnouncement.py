from pathlib import Path

from flask import Blueprint, abort, current_app, redirect, render_template, url_for
from flask_login import current_user, login_required

from ..authentication import roles_required
from ..extensions import db
from ..forms.announcement_form import AnnouncementForm
from ..models.announcement_models import Announcement, AnnouncementGrade, AnnouncementTarget
from ..models.grades import GRADE_LABELS
from ..models.helper_queries import getClassesByTeacher
from ..models.user_models import UserRole
from ..uploads import (
    ALLOWED_EXTENSIONS,
    MAX_ATTACHMENT_BYTES,
    MAX_ATTACHMENTS,
    delete_attachment_files,
    save_attachment,
)

bp = Blueprint("compose", __name__)

ADMIN_ROLES = {UserRole.ADMINISTRATOR, UserRole.SUPERADMIN}
CAN_POST = (UserRole.TEACHER, UserRole.ADMINISTRATOR, UserRole.SUPERADMIN)


def build_form() -> AnnouncementForm:
    """The announcement form for the logged-in user. GET and POST must both use this.

    Teachers may only send to their own classes, so only those are passed in.
    The form treats these as the allowed choices, which is what stops a teacher
    from posting to someone else's class.
    """
    is_admin = current_user.role in ADMIN_ROLES
    classes = [] if is_admin else getClassesByTeacher(current_user.id)
    return AnnouncementForm(is_admin=is_admin, classes=classes)


def save_announcement(form: AnnouncementForm, author_id: int, upload_dir: Path) -> Announcement:
    """Create the announcement, its grades and its attachments from a validated form.

    Files are written first, then the database row. If anything fails, the
    files written so far are deleted and the error is re-raised.
    """
    target = form.target.data
    announcement = Announcement(
        title=form.title.data,
        content=form.content.data,  # already sanitized by the form's filter
        event_date=form.event_date.data,
        author_id=author_id,
        target=target,
        # Validation doesn't clear fields that don't apply to the chosen
        # target, so only read the ones that do.
        class_id=form.class_id.data if target == AnnouncementTarget.SPECIFIC_CLASS else None,
        grades=[AnnouncementGrade(grade=g) for g in form.grades.data]
               if target == AnnouncementTarget.SPECIFIC_GRADES else [],
    )

    saved = []
    try:
        for file in form.attachments.data or []:
            saved.append(save_attachment(file, upload_dir))
        announcement.attachments = saved
        db.session.add(announcement)
        db.session.commit()
    except Exception:
        # Undo both halves, then let the error through so it's logged and the
        # user sees an error page rather than a false "sent".
        db.session.rollback()
        delete_attachment_files(saved, upload_dir)
        raise
    return announcement


def audience_label(announcement: Announcement) -> str:
    """Who the announcement went to, in words: "Everyone", "Grades 6th, 7th", "Math 6"."""
    match announcement.target:
        case AnnouncementTarget.ALL_SCHOOL:
            return "Everyone"
        case AnnouncementTarget.SPECIFIC_GRADES:
            return "Grades " + ", ".join(GRADE_LABELS[g.grade] for g in announcement.grades)
        case AnnouncementTarget.ALL_TEACHER_CLASSES:
            return "All of my classes"
        case AnnouncementTarget.SPECIFIC_CLASS:
            return announcement.school_class.name if announcement.school_class else "A class"


@bp.route("/announcements/new", methods=["GET", "POST"])
@login_required
@roles_required(*CAN_POST)
def new_announcement():
    form = build_form()

    # validate_on_submit() is False on GET, so a GET just shows the empty form.
    if form.validate_on_submit():
        announcement = save_announcement(form, current_user.id,
                                         Path(current_app.config["UPLOAD_FOLDER"]))
        # Post/Redirect/Get: refreshing the next page can't send it twice.
        return redirect(url_for("compose.announcement_sent", announcement_id=announcement.id), code=303)

    # A failed POST shows the form again with its errors (422); a GET is a plain 200.
    status = 422 if form.is_submitted() else 200
    return render_template("createAnnouncement.html", form=form,
                           is_admin=current_user.role in ADMIN_ROLES,
                           max_attachments=MAX_ATTACHMENTS,
                           max_attachment_mb=MAX_ATTACHMENT_BYTES // (1024 * 1024),
                           accept=",".join(f".{ext}" for ext in ALLOWED_EXTENSIONS)), status


@bp.get("/announcements/<int:announcement_id>/sent")
@login_required
@roles_required(*CAN_POST)
def announcement_sent(announcement_id: int):
    announcement = db.get_or_404(Announcement, announcement_id)
    # Only the author sees this confirmation. 404, not 403, so it doesn't
    # reveal which announcement ids exist.
    if announcement.author_id != current_user.id:
        abort(404)
    return render_template("announcementSent.html", a=announcement,
                           audience=audience_label(announcement))
