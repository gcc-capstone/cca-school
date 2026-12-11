from flask import Flask, current_app
from flask_login import LoginManager

from ..extensions import db
from ..models.user_models import User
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