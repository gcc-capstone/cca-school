from functools import wraps

from flask import Flask, abort, current_app
from flask_login import LoginManager, current_user

from ..extensions import db
from ..models.user_models import User, UserRole
from .hashing import PasswordHasher


# Create the login manager once at runtime
login_manager = LoginManager()
login_manager.login_view = "auth.login" # pyright: ignore[reportAttributeAccessIssue]
login_manager.login_message = "Please log in to access this page"
login_manager.login_message_category = "warning"
login_manager.session_protection = "strong"

@login_manager.user_loader
def load_user(user_id: str) -> User | None:
    """Turns the user_id into a User if the id is valid"""
    return db.session.get(User, int(user_id))

def init_auth(app: Flask) -> None:
    login_manager.init_app(app)
    app.extensions["password_hasher"] = PasswordHasher(app.config["PEPPER"])

def get_hasher() -> PasswordHasher:
    return current_app.extensions["password_hasher"]

def roles_required(*roles: UserRole):
    """Only let users with one of these roles into the view; everyone else gets 403.

    Put it *below* @login_required, so anonymous visitors are sent to log in
    instead of getting a 403:

        @bp.get("/somewhere")
        @login_required
        @roles_required(UserRole.TEACHER, UserRole.ADMINISTRATOR)
        def view(): ...
    """
    def decorator(view):
        @wraps(view)  # keep the view's name, which Flask uses for its endpoint
        def wrapped(*args, **kwargs):
            if current_user.role not in roles:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator
