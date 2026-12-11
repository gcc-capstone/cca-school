from extensions import db
from enum import Enum
from sqlalchemy import Date, Enum as SQLAlchemyEnum, Integer, String, UniqueConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

class TransportationType(Enum):
    BUS = "Bus"
    PICK_UP = "Pick Up"
    WALKING = "Walking"
    DRIVING = "Driving"
    EXTRACURRICULAR = "Extracurricular"
    OTHER = "Other"

class WeekDay(Enum):
    MONDAY = "Monday"
    TUESDAY = "Tuesday"
    WEDNESDAY = "Wednesday"
    THURSDAY = "Thursday"
    FRIDAY = "Friday"

class Student(db.Model):
    __tablename__ = 'students'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    fname: Mapped[str] = mapped_column(String(32), nullable=False)
    lname: Mapped[str] = mapped_column(String(32), nullable=False)
    transportation_schedules: Mapped[list["TransportationSchedule"]] = relationship("TransportationSchedule", 
        back_populates="student",
        cascade="all, delete-orphan")
    transportation_overrides: Mapped[list["TransportationOverride"]] = relationship("TransportationOverride", 
        back_populates="student",
        cascade="all, delete-orphan")
    enrollments: Mapped[list["ClassStudent"]] = relationship("ClassStudent",
        back_populates="student",
        cascade="all, delete-orphan")
    

class TransportationSchedule(db.Model):
    __tablename__ = 'transportation_schedules'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"), nullable=False)
    transportation_type: Mapped[TransportationType] = mapped_column(SQLAlchemyEnum(TransportationType), nullable=False)
    week_day: Mapped[WeekDay] = mapped_column(SQLAlchemyEnum(WeekDay), nullable=False)
    student: Mapped["Student"] = relationship("Student", back_populates="transportation_schedules", nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "week_day",
            name="unique_student_weekday"
        )
    )

class TransportationOverride(db.Model):
    __tablename__ = "transportation_overrides"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"), nullable=False)
    date: Mapped[date] = mapped_column(Date, nullable=False)
    transportation_type: Mapped[TransportationType] = mapped_column(SQLAlchemyEnum(TransportationType), nullable=False)
    student: Mapped["Student"] = relationship("Student", back_populates="transportation_overrides", nullable=False)

    
    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "date",
            name="unique_student_override_date"
        )
    )

class ParentStudent(db.Model):
    __tablename__ = "parent_students"
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"), primary_key=True)
    parent_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)