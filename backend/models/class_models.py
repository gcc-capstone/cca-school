from ..extensions import db
from sqlalchemy import Boolean, Enum as SQLAlchemyEnum, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship


class SchoolClass(db.Model):
    __tablename__ = 'classes'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(64), nullable=False)

    students: Mapped[list["ClassStudent"]] = relationship("ClassStudent", 
        back_populates="school_class",
        cascade="all, delete-orphan")
    teachers: Mapped[list["TeacherClass"]] = relationship("TeacherClass", 
        back_populates="school_class",
        cascade="all, delete-orphan")


class ClassStudent(db.Model):
    __tablename__ = 'class_students'
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"), primary_key=True)
    class_id: Mapped[int] = mapped_column(ForeignKey("classes.id"), primary_key=True)

    student: Mapped["Student"] = relationship("Student", back_populates="enrollments")
    school_class: Mapped["SchoolClass"] = relationship("SchoolClass", back_populates="students")


class TeacherClass(db.Model):
    __tablename__ = 'teacher_classes'
    teacher_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    class_id: Mapped[int] = mapped_column(ForeignKey("classes.id"), primary_key=True)

    teacher: Mapped["User"] = relationship("User", back_populates="teaching_classes")
    school_class: Mapped["SchoolClass"] = relationship("SchoolClass", back_populates="teachers")
