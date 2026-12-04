from extensions import db
from enum import Enum
from sqlalchemy import (
    Date,
    DateTime,
    Enum as SQLAlchemyEnum,
    ForeignKey,
    Integer,
    String,
    Text
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

class AnnouncementTarget(Enum):
    ALL_SCHOOL = "all_school"
    ALL_TEACHER_CLASSES = "all_teacher_classes"
    SPECIFIC_CLASS = "specific_class"
    SPECIFIC_GRADES = "specific_grades"

class Announcement(db.Model):
    __tablename__ = 'announcements'
    id: Mapped[int] = mapped_column(Integer(), primary_key=True, autoincrement=True)
    posted: Mapped[date] = mapped_column(Date, default=date.today)
    title: Mapped[str] = mapped_column(String(64))
    subject: Mapped[str | None] = mapped_column(String(128), nullable=True)
    content: Mapped[str] = mapped_column(Text)
    event_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    target: Mapped[AnnouncementTarget] = mapped_column(SQLAlchemyEnum(AnnouncementTarget))

    author: Mapped["User"] = relationship("User", back_populates="announcements")
    