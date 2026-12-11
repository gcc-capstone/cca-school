"""Reset the local database and fill it with test users.

Run from anywhere:

    python test-scripts/seed_test_users.py

WARNING: this DELETES every table and all data in the database, then
recreates the tables empty and adds the users below. It only touches the
local SQLite file (instance/data.db) unless you pass --force, so it can't
wipe a real database by accident when DATABASE_URL is set.

Test accounts (all passwords are for local testing only):

    Role           Email                       Password
    -------------  --------------------------  ---------------
    SuperAdmin     superadmin@example.com      SuperAdmin123!
    Administrator  admin@example.com           Admin123!
    Teacher        teacher@example.com         Teacher123!
    Parent         parent@example.com          Parent123!
    Parent         inactive@example.com        Inactive123!   <- is_active=False: login is refused
"""

import os
import sys
from pathlib import Path

# This folder isn't part of the backend package, so put the project root on
# the import path to be able to `import backend`.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from backend import create_app  # noqa: E402
from backend.authentication import get_hasher  # noqa: E402
from backend.extensions import db  # noqa: E402
from backend.models.class_models import SchoolClass, TeacherClass  # noqa: E402
from backend.models.user_models import User, UserRole  # noqa: E402


TEST_USERS = [
    {
        "full_name": "Sam Super",
        "role": UserRole.SUPERADMIN,
        "email": "superadmin@example.com",
        "password": "SuperAdmin123!",  # Password: SuperAdmin123!
        "phone": "555-0100",
    },
    {
        "full_name": "Alex Admin",
        "role": UserRole.ADMINISTRATOR,
        "email": "admin@example.com",
        "password": "Admin123!",  # Password: Admin123!
        "phone": "555-0101",
    },
    {
        "full_name": "Taylor Teacher",
        "role": UserRole.TEACHER,
        "email": "teacher@example.com",
        "password": "Teacher123!",  # Password: Teacher123!
        "phone": "555-0102",
    },
    {
        "full_name": "Pat Parent",
        "role": UserRole.PARENT,
        "email": "parent@example.com",
        "password": "Parent123!",  # Password: Parent123!
        "phone": "555-0103",
    },
    {
        # Deactivated account: the password is correct, but login_user()
        # refuses inactive users, so logging in should fail. Use it to test that.
        "full_name": "Ivy Inactive",
        "role": UserRole.PARENT,
        "email": "inactive@example.com",
        "password": "Inactive123!",  # Password: Inactive123!
        "phone": None,
        "is_active": False,
    },
]


# Classes for the create-announcement form. The teacher teaches the first two;
# "Art 8" belongs to nobody, for checking that teachers can't post to it.
TEST_CLASSES = [
    {"name": "Math 6", "teacher": "teacher@example.com"},
    {"name": "Science 6", "teacher": "teacher@example.com"},
    {"name": "Art 8", "teacher": None},
]


def main() -> None:
    if os.environ.get("DATABASE_URL") and "--force" not in sys.argv:
        sys.exit(
            "DATABASE_URL is set, so this would wipe that database, not the local one.\n"
            "Re-run with --force if you really mean it."
        )

    app = create_app()
    with app.app_context():
        print(f"Database: {app.config['SQLALCHEMY_DATABASE_URI']}")

        # Wipe everything and rebuild the tables from the current models.
        db.drop_all()
        db.create_all()
        print("Cleared all tables.")

        hasher = get_hasher()
        for data in TEST_USERS:
            user = User(
                full_name=data["full_name"],
                role=data["role"],
                email=data["email"].lower(),
                password_hash=hasher.hash(data["password"]),
                phone=data["phone"],
                is_active=data.get("is_active", True),
            )
            db.session.add(user)
        db.session.commit()

        print(f"Added {len(TEST_USERS)} users:")
        for data in TEST_USERS:
            status = "" if data.get("is_active", True) else "  (inactive)"
            print(f"  {data['role'].value:<14} {data['email']:<26} {data['password']}{status}")

        for data in TEST_CLASSES:
            school_class = SchoolClass(name=data["name"])
            if data["teacher"]:
                teacher = db.session.scalar(db.select(User).filter_by(email=data["teacher"]))
                school_class.teachers.append(TeacherClass(teacher=teacher))
            db.session.add(school_class)
        db.session.commit()
        print(f"Added {len(TEST_CLASSES)} classes:")
        for data in TEST_CLASSES:
            print(f"  {data['name']:<14} taught by {data['teacher'] or '(nobody)'}")


if __name__ == "__main__":
    main()
