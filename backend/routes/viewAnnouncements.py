from datetime import date
from types import SimpleNamespace

from flask import Blueprint, render_template

# ---- Uncomment once the models import cleanly (see notes at the bottom) ----
# from flask_login import current_user
# from sqlalchemy.orm import selectinload
# from ..extensions import db
# from ..models.announcement_models import Announcement
# from ..models.user_models import User, UserRole

bp = Blueprint("announcements", __name__)


# ---- Fake data (stand-in until the database is populated) ----
# Shaped like the real models: Announcement.author is a User, User.role
# matches UserRole values, and the dates are real `date` objects.
_OFFICE = SimpleNamespace(id=1, full_name="Pigeon Academy Office", role="Administrator")
_RIVERA = SimpleNamespace(id=2, full_name="Mr. Daniel Rivera", role="Teacher")

FAKE_ANNOUNCEMENTS = [
    SimpleNamespace(id=1, title="Fall Parent-Teacher Conferences", author=_OFFICE,
                    target="all_school", event_date=date(2026, 11, 5), posted=date(2026, 10, 20)),
    SimpleNamespace(id=2, title="6th Grade Science Fair Project Guidelines", author=_RIVERA,
                    target="specific_grades", event_date=date(2026, 11, 12), posted=date(2026, 10, 19)),
    SimpleNamespace(id=3, title="Picture Day", author=_OFFICE,
                    target="all_school", event_date=date(2026, 10, 29), posted=date(2026, 10, 18)),
    SimpleNamespace(id=4, title="Field Trip to the Riverside Nature Center", author=_RIVERA,
                    target="specific_class", event_date=date(2026, 10, 30), posted=date(2026, 10, 17)),
    SimpleNamespace(id=5, title="Early Dismissal for Staff Development", author=_OFFICE,
                    target="all_school", event_date=date(2026, 11, 6), posted=date(2026, 10, 16)),
]

# Attachments aren't in the models yet; keyed by announcement id until they are.
FAKE_ATTACHMENTS = {
    1: [{"name": "schedule.pdf"}],
    2: [{"name": "rubric.pdf"}, {"name": "example.jpg"}],
    3: [{"name": "order-form.pdf"}, {"name": "backdrop.jpg"}],
    4: [{"name": "permission-slip.pdf"}, {"name": "map.jpg"}],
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


def to_card(a):
    """Turn an Announcement into the fields viewAnnouncements.html uses."""
    return {
        "id": a.id,
        "title": a.title,
        "event_date": a.event_date,
        "author": a.author.full_name,
        "source": "school" if _role_value(a.author.role) in SCHOOL_ROLES else "teacher",
        "attachments": FAKE_ATTACHMENTS.get(a.id, []),  # TODO: a.attachments once that model exists
    }


# ---- Custom Jinja filter: date(2026, 11, 5) -> "Nov 5, 2026" ----
@bp.app_template_filter("fmt_date")
def fmt_date(value):
    if value is None:
        return ""
    return f"{value:%b} {value.day}, {value.year}"


# ---- The page route ----
@bp.route("/announcements")
def view_announcements():
    user_role = "Parent"   # TEMPORARY until login is set up
    # user_role = _role_value(current_user.role)
    role = TEMPLATE_ROLES[user_role]

    read_ids = {4, 5}      # TEMPORARY until read-tracking exists

    # ---- Real query (uncomment when the database is ready) ----
    # stmt = (db.select(Announcement)
    #           .options(selectinload(Announcement.author))
    #           .order_by(Announcement.posted.desc(), Announcement.id.desc())
    #           .limit(12))
    # if role == "admin":
    #     # Admins only see announcements sent by the school
    #     stmt = (stmt.join(Announcement.author)
    #                 .where(User.role.in_([UserRole.ADMINISTRATOR, UserRole.SUPERADMIN])))
    # # TODO: for parents, filter by Announcement.target (their kids' classes / grades)
    # announcements = db.session.execute(stmt).scalars().all()

    # ---- Fake version of the query above ----
    announcements = FAKE_ANNOUNCEMENTS
    if role == "admin":
        announcements = [a for a in announcements if _role_value(a.author.role) in SCHOOL_ROLES]
    announcements = sorted(announcements, key=lambda a: (a.posted, a.id), reverse=True)[:12]

    return render_template("viewAnnouncements.html",
                           role=role, read_ids=read_ids,
                           announcements=[to_card(a) for a in announcements])


# Notes before switching to the real query:
#   - announcement_models.py and user_models.py use `from extensions import db`;
#     inside the backend package it needs to be `from ..extensions import db`.
#   - announcement_models.py uses `date` without `from datetime import date`.
