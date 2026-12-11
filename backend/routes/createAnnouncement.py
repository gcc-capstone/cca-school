from flask import Blueprint, render_template
from flask_login import current_user, login_required

from ..authentication import roles_required
from ..forms.announcement_form import AnnouncementForm
from ..models.helper_queries import getClassesByTeacher
from ..models.user_models import UserRole
from ..uploads import ALLOWED_EXTENSIONS, MAX_ATTACHMENT_BYTES, MAX_ATTACHMENTS

bp = Blueprint("compose", __name__)

ADMIN_ROLES = {UserRole.ADMINISTRATOR, UserRole.SUPERADMIN}


def build_form() -> AnnouncementForm:
    """The announcement form for the logged-in user.

    Teachers may only send to their own classes, so only those are passed in.
    The form treats these as the allowed choices, which is what stops a teacher
    from posting to someone else's class.
    """
    is_admin = current_user.role in ADMIN_ROLES
    classes = [] if is_admin else getClassesByTeacher(current_user.id)
    return AnnouncementForm(is_admin=is_admin, classes=classes)


@bp.get("/announcements/new")
@login_required
@roles_required(UserRole.TEACHER, UserRole.ADMINISTRATOR, UserRole.SUPERADMIN)
def new_announcement():
    form = build_form()
    return render_template("createAnnouncement.html", form=form,
                           is_admin=current_user.role in ADMIN_ROLES,
                           max_attachments=MAX_ATTACHMENTS,
                           max_attachment_mb=MAX_ATTACHMENT_BYTES // (1024 * 1024),
                           accept=",".join(f".{ext}" for ext in ALLOWED_EXTENSIONS))
