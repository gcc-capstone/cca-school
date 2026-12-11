"""Database models.

Importing every model module here registers all tables with SQLAlchemy, so
string references in relationships (e.g. relationship("TeacherClass")) can
be resolved no matter which model is imported first.
"""

from . import announcement_models, class_models, student_models, user_models
