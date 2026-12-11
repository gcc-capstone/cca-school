from ..extensions import db
from enum import Enum
from sqlalchemy import (
    CheckConstraint,
    Date,
    Enum as SQLAlchemyEnum,
    ForeignKey,
    Integer,
    String,
    Text
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date

class AnnouncementTarget(Enum):
    ALL_SCHOOL = "all_school"
    ALL_TEACHER_CLASSES = "all_teacher_classes"
    SPECIFIC_CLASS = "specific_class"
    SPECIFIC_GRADES = "specific_grades"

class Announcement(db.Model):
    __tablename__ = 'announcements'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    posted: Mapped[date] = mapped_column(Date, default=date.today)
    title: Mapped[str] = mapped_column(String(64))
    subject: Mapped[str | None] = mapped_column(String(128), nullable=True)
    content: Mapped[str] = mapped_column(Text)
    event_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    target: Mapped[AnnouncementTarget] = mapped_column(SQLAlchemyEnum(AnnouncementTarget))
    author: Mapped["User"] = relationship("User", back_populates="announcements")

    # Only set when target is SPECIFIC_CLASS (enforced by the check constraint below).
    class_id: Mapped[int | None] = mapped_column(ForeignKey("classes.id"), nullable=True, index=True)
    school_class: Mapped["SchoolClass | None"] = relationship("SchoolClass")

    __table_args__ = (
        # SQLAlchemy stores the enum's *name* (SPECIFIC_CLASS), not its value.
        CheckConstraint(
            "(target = 'SPECIFIC_CLASS') = (class_id IS NOT NULL)",
            name="ck_announcement_class_matches_target",
        ),
    )

    attachments: Mapped[list["Attachment"]] = relationship("Attachment", back_populates="announcement",
        cascade="all, delete-orphan")


class Attachment(db.Model):
    __tablename__ = 'attachments'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    kind: Mapped[str] = mapped_column(String(100), nullable=False)
    file_path: Mapped[str] = mapped_column(String(255), nullable=False)
    size: Mapped[int] = mapped_column(Integer, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    announcement_id: Mapped[int] = mapped_column(ForeignKey("announcements.id"), nullable=False, index=True)
    announcement: Mapped["Announcement"] = relationship("Announcement", back_populates="attachments")
    