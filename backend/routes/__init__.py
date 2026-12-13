"""Registers every route blueprint with the app.

To add a page group: create backend/routes/somethingBP.py that defines
`bp = Blueprint(...)`, then import and add it to BLUEPRINTS below.
"""

from flask import Flask

from .mainBP import bp as main_bp
from .viewAnnouncements import bp as announcements_bp
from .loginBP import bp as auth_bp
from .createAnnouncement import bp as compose_bp
from .editUsers import bp as users_bp

BLUEPRINTS = (
    main_bp,
    announcements_bp,
    auth_bp,
    compose_bp,
    users_bp,
)


def register_routes(app: Flask) -> None:
    for blueprint in BLUEPRINTS:
        app.register_blueprint(blueprint)
