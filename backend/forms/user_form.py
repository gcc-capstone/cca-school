from collections.abc import Iterable

from flask_wtf import FlaskForm
from sqlalchemy import select
from wtforms import EmailField, PasswordField, SelectField, StringField, TelField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional, ValidationError

from ..extensions import db
from ..models.user_models import User, UserRole

MIN_PASSWORD_LENGTH = 8


def _strip(value):
    return value.strip() if value else value


def _normalize_email(value):
    """Login looks emails up in lowercase, so they must be saved that way too."""
    return value.strip().lower() if value else value


class UserForm(FlaskForm):
    full_name = StringField("Full name", filters=[_strip],
                            validators=[DataRequired(), Length(max=128)])
    email = EmailField("Email", filters=[_normalize_email],
                       validators=[DataRequired(), Email(), Length(max=255)])
    phone = TelField("Phone (optional)", filters=[_strip],
                     validators=[Optional(), Length(max=20)])

    # Choices are set per user in __init__. coerce turns the submitted string
    # back into the enum, so form.role.data is a UserRole. Anything not in the
    # choices is rejected, so an admin can't create a SuperAdmin by editing the page.
    role = SelectField("Role", coerce=UserRole, validators=[DataRequired()])

    # The starting password the admin gives the new user.
    password = PasswordField("Password", validators=[
        DataRequired(),
        Length(min=MIN_PASSWORD_LENGTH,
               message=f"Password must be at least {MIN_PASSWORD_LENGTH} characters."),
    ])
    confirm_password = PasswordField("Confirm password", validators=[
        DataRequired(), EqualTo("password", message="Passwords must match."),
    ])

    def __init__(self, *args, roles: Iterable[UserRole], **kwargs):
        super().__init__(*args, **kwargs)
        self.role.choices = [(r.value, r.value) for r in roles]

    # WTForms runs validate_<fieldname> methods automatically, after the field's own validators.
    def validate_email(self, field):
        if db.session.scalar(select(User.id).where(User.email == field.data)):
            raise ValidationError("A user with this email already exists.")
