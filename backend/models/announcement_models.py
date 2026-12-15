from ..extensions import db
from enum import Enum
from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    Enum as SQLAlchemyEnum,
    ForeignKey,
    Integer,
    SmallInteger,
    String,
    Text
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date, datetime, timezone
from .grades import MAX_GRADE, MIN_GRADE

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

    # Only used when target is SPECIFIC_GRADES. A check constraint can't enforce
    # that (it only sees one row of one table), so the form validates it.
    grades: Mapped[list["AnnouncementGrade"]] = relationship("AnnouncementGrade",
        back_populates="announcement",
        cascade="all, delete-orphan",
        order_by="AnnouncementGrade.grade")

    # Who has opened this announcement (see AnnouncementRead).
    reads: Mapped[list["AnnouncementRead"]] = relationship("AnnouncementRead",
        back_populates="announcement",
        cascade="all, delete-orphan")


class AnnouncementGrade(db.Model):
    """One grade an announcement is sent to (see models/grades.py for the numbering)."""
    __tablename__ = 'announcement_grades'
    announcement_id: Mapped[int] = mapped_column(ForeignKey("announcements.id"), primary_key=True)
    grade: Mapped[int] = mapped_column(SmallInteger, primary_key=True)
    announcement: Mapped["Announcement"] = relationship("Announcement", back_populates="grades")

    __table_args__ = (
        CheckConstraint(f"grade BETWEEN {MIN_GRADE} AND {MAX_GRADE}", name="ck_announcement_grade_range"),
    )


class Attachment(db.Model):
    __tablename__ = 'attachments'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    kind: Mapped[str] = mapped_column(String(100), nullable=False)
    file_path: Mapped[str] = mapped_column(String(255), nullable=False)
    size: Mapped[int] = mapped_column(Integer, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    announcement_id: Mapped[int] = mapped_column(ForeignKey("announcements.id"), nullable=False, index=True)
    announcement: Mapped["Announcement"] = relationship("Announcement", back_populates="attachments")
    

class AnnouncementRead(db.Model):
    """One user has opened one announcement.

    Only reads are stored, so a new announcement is unread for everyone until
    they open it: nothing needs to happen when it's posted.
    """
    __tablename__ = 'announcement_reads'
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    announcement_id: Mapped[int] = mapped_column(ForeignKey("announcements.id"), primary_key=True)
    read_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
    announcement: Mapped["Announcement"] = relationship("Announcement", back_populates="reads")
