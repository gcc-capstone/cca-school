from ..extensions import db
from enum import Enum
from flask_login import UserMixin
from sqlalchemy import Boolean, Enum as SQLAlchemyEnum, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship


class UserRole(Enum):
    ADMINISTRATOR = "Administrator"
    TEACHER = "Teacher"
    PARENT = "Parent"
    SUPERADMIN = "SuperAdmin"


class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(String(128))
    role: Mapped[UserRole] = mapped_column(SQLAlchemyEnum(UserRole))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    teaching_classes: Mapped[list["TeacherClass"]] = relationship("TeacherClass",
        back_populates="teacher",
        cascade="all, delete-orphan")
    announcements: Mapped[list["Announcement"]] = relationship("Announcement",back_populates="author")


#Possible future UserPreferences table depending on how we want to handle that

#Possible ThemeSetting table depending on if we want to handle that solely in frontend or not


 