from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import select

from ..authentication import get_hasher, roles_required
from ..extensions import db
from ..forms.user_form import UserForm
from ..models.user_models import User, UserRole

bp = Blueprint("users", __name__)

CAN_MANAGE_USERS = {UserRole.ADMINISTRATOR, UserRole.SUPERADMIN}

# ?key= value on the list page -> the roles it shows ("admin" includes SuperAdmin)
LIST_ROLES = {
    "admin": (UserRole.ADMINISTRATOR, UserRole.SUPERADMIN),
    "teacher": (UserRole.TEACHER,),
    "parent": (UserRole.PARENT,),
}

# The reverse: which list a user of each role appears on
LIST_KEY = {role: key for key, roles in LIST_ROLES.items() for role in roles}

# Which roles each kind of admin may create, in the order the dropdown shows them.
# SuperAdmins: any role. Administrators: teachers and parents only.
# Teacher comes first, so it's the default and nobody makes a SuperAdmin by accident.
CREATABLE_ROLES = {
    UserRole.SUPERADMIN: (UserRole.TEACHER, UserRole.PARENT, UserRole.ADMINISTRATOR, UserRole.SUPERADMIN),
    UserRole.ADMINISTRATOR: (UserRole.TEACHER, UserRole.PARENT),
}

# Order of roles on the list pages: SuperAdmins above Administrators on the admin list
ROLE_ORDER = {UserRole.SUPERADMIN: 0, UserRole.ADMINISTRATOR: 1, UserRole.TEACHER: 2, UserRole.PARENT: 3}


def can_manage(actor: User, target: User) -> bool:
    """Whether actor may deactivate or reactivate target. Both actions use the same rules:
    nobody can change their own account, SuperAdmins can change anyone else, and
    Administrators can change only Teachers and Parents."""
    if actor.id == target.id:
        return False
    if actor.role == UserRole.SUPERADMIN:
        return True
    if actor.role == UserRole.ADMINISTRATOR:
        return target.role in (UserRole.TEACHER, UserRole.PARENT)
    return False


@bp.before_request
def admins_only():
    """Runs before every route in this file, so all /users pages are covered,
    including ones added later.

    Logged-out visitors pass through here and @login_required sends them to log in.
    Logged-in users who aren't admins go to the home page with a message,
    instead of the bare 403 page that @roles_required would give them.
    """
    if current_user.is_authenticated and current_user.role not in CAN_MANAGE_USERS:
        flash("You must be an admin or superadmin to access that page. If you have an "
              "IT administration account please log out and sign into that account", "error")
        return redirect(url_for("main.index"))


def build_user_form() -> UserForm:
    """The add-user form for the logged-in admin. GET and POST must both use this,
    so the role choices, and therefore what the form accepts, match their permissions."""
    return UserForm(roles=CREATABLE_ROLES[current_user.role])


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
        # No ?key= (or one that isn't a list): send them to pick a list instead
        return redirect(url_for("users.manage_users"))

    users = db.session.scalars(
        select(User).where(User.role.in_(roles)).order_by(User.full_name)
    ).all()
    # Sorting keeps the name order within each role, so SuperAdmins come first, A to Z
    users = sorted(users, key=lambda u: ROLE_ORDER[u.role])
    return render_template("listUsers.html", key=key, users=users, can_manage=can_manage)


def set_active(user_id: int, active: bool):
    """Deactivate (soft delete) or reactivate a user, then go back to their list."""
    user = db.get_or_404(User, user_id)
    if not can_manage(current_user, user):
        if user.id == current_user.id:
            flash("You can't delete or reinstate your own account.", "error")
        else:
            flash("Only superadmins can delete or reinstate IT administration accounts.", "error")
        return redirect(url_for("users.list_users", key=LIST_KEY[user.role]), code=303)

    user.is_active = active
    db.session.commit()
    flash(f"{'Reactivated' if active else 'Deactivated'} {user.full_name}.", "success")
    # Post/Redirect/Get: refreshing the list can't send the action again.
    return redirect(url_for("users.list_users", key=LIST_KEY[user.role]), code=303)


@bp.post("/users/<int:user_id>/deactivate")
@login_required
@roles_required(*CAN_MANAGE_USERS)
def deactivate_user(user_id: int):
    return set_active(user_id, False)


@bp.post("/users/<int:user_id>/reactivate")
@login_required
@roles_required(*CAN_MANAGE_USERS)
def reactivate_user(user_id: int):
    return set_active(user_id, True)


@bp.route("/users/new", methods=["GET", "POST"])
@login_required
@roles_required(*CAN_MANAGE_USERS)
def add_user():
    """GET shows the add-user form; POST creates the user.

    An optional ?key=admin|teacher|parent pre-selects the role, so an
    "Add teacher" button on the teacher list can link straight here.
    """
    form = build_user_form()

    if not form.is_submitted():
        allowed = CREATABLE_ROLES[current_user.role]
        preselect = [r for r in LIST_ROLES.get(request.args.get("key", ""), ()) if r in allowed]
        if preselect:
            form.role.data = preselect[0]  # for "admin", Administrator rather than SuperAdmin

    # validate_on_submit() is False on GET, so a GET just shows the empty form.
    if form.validate_on_submit():
        user = User(
            full_name=form.full_name.data,
            email=form.email.data,  # already lowercased by the form's filter
            phone=form.phone.data or None,
            role=form.role.data,
            password_hash=get_hasher().hash(form.password.data),
            is_active=True,
        )
        db.session.add(user)
        db.session.commit()
        flash(f"Added {user.full_name} as {user.role.value}.", "success")
        # Post/Redirect/Get: refreshing the next page can't create the user twice.
        return redirect(url_for("users.list_users", key=LIST_KEY[user.role]), code=303)

    # A failed POST shows the form again with its errors (422); a GET is a plain 200.
    status = 422 if form.is_submitted() else 200
    # Back and Cancel return to the list they came from, or to the manage page.
    # Kept on POST too, because the form posts back to this same URL with its ?key=.
    key = request.args.get("key", "")
    back_url = (url_for("users.list_users", key=key) if key in LIST_ROLES
                else url_for("users.manage_users"))
    return render_template("addUser.html", form=form, back_url=back_url), status
