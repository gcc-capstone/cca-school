from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import select

from ..authentication import get_hasher, roles_required
from ..extensions import db
from ..models.user_models import User, UserRole

bp = Blueprint("users", __name__)

CAN_MANAGE_USERS = {UserRole.ADMINISTRATOR, UserRole.SUPERADMIN}

# ?key= value on the list page -> the roles it shows ("admin" includes SuperAdmin)
LIST_ROLES = {
    "admin": (UserRole.ADMINISTRATOR, UserRole.SUPERADMIN),
    "teacher": (UserRole.TEACHER,),
    "parent": (UserRole.PARENT,),
}


@bp.get("/users")
@login_required
@roles_required(*CAN_MANAGE_USERS)
def manage_users():
    """Home page: buttons for the admin, teacher and parent lists."""
    return render_template("manageUsers.html")


@bp.get("/users/list")
@login_required
@roles_required(*CAN_MANAGE_USERS)
def list_users():
    """Every user in one category, chosen by ?key=admin|teacher|parent."""
    key = request.args.get("key", "")
    roles = LIST_ROLES.get(key)
    if roles is None:
        abort(404)

    users = db.session.scalars(
        select(User).where(User.role.in_(roles)).order_by(User.full_name)
    ).all()
    return render_template("listUsers.html", key=key, users=users)

