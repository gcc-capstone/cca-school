from ..extensions import db

from datetime import date
from .user_models import User, UserRole
from .student_models import Student, ParentStudent, TransportationOverride, TransportationSchedule
from .class_models import ClassStudent, SchoolClass, TeacherClass
from .announcement_models import Announcement


#User helper database queries

def getUserById(user_id: int):
    return db.session.execute(
        db.select(User).where(User.id == id)
    ).scalar_one_or_none()

def getUserByEmail(email: str):
    return db.session.execute(
        db.select(User).filter_by(email=email)
    ).scalar_one_or_none()

def getUsersByRole(role: UserRole):
    return db.session.execute(
        db.select(User).where(User.role == role)
    ).scalars().all()


#Student helper queries

def getStudentById(student_id: int):
    return db.session.execute(
        db.select(Student).where(Student.id == id)
    ).scalar_one_or_none()

def getStudentsByParent(parent_id: int):
    return db.session.execute(
        db.select(Student)
        .join(ParentStudent)
        .where(ParentStudent.parent_id == parent_id)
    ).scalars().all()

def getStudentsByClass(class_id: int):
    return db.session.execute(
        db.select(Student)
        .join(ClassStudent)
        .where(ClassStudent.class_id == class_id)
    ).scalars().all()

def searchStudentsByName(name: str):
    return db.session.execute(
        db.select(Student).where(
            Student.fname.ilike(f"%{name}%")
            | Student.lname.ilike(f"%{name}%")
        )
    ).scalars().all()

#Classes helper queries

def getClassById(class_id: int):
    return db.session.execute(
        db.select(SchoolClass).where(SchoolClass.id == id)
    ).scalar_one_or_none()

def getClassesByTeacher(teacher_id):
    return db.session.execute(
        db.select(SchoolClass)
        .join(TeacherClass)
        .where(
            TeacherClass.teacher_id == teacher_id
        )
    ).scalars().all()

#Announcements helper queries

def getAnnouncementById(announcement_id: int):
    return db.session.execute(
        db.select(Announcement).where(Announcement.id == id)
    ).scalar_one_or_none()


#Transportation helper queries

def getWeeklySchedule(student_id: int):
    return db.session.execute(
        db.select(TransportationSchedule).where(
            TransportationSchedule.student_id == student_id
        )
    ).scalars().all()

def getTransportationOverride(student_id: int, target_date: date):
    return db.session.execute(
        db.select(TransportationOverride).where(
            TransportationOverride.student_id == student_id,
            TransportationOverride.date == date
        )
    ).scalar_one_or_none()