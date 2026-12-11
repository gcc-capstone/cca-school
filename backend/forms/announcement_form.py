from collections.abc import Iterable
from datetime import date

from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileSize, MultipleFileField
from wtforms import DateField, RadioField, SelectField, SelectMultipleField, StringField, TextAreaField
from wtforms.validators import DataRequired, InputRequired, Length, ValidationError
from wtforms.widgets import CheckboxInput, ListWidget

from ..models.announcement_models import AnnouncementTarget
from ..models.class_models import SchoolClass
from ..models.grades import GRADE_LABELS
from ..sanitize import clean_html, html_has_text
from ..uploads import ALLOWED_EXTENSIONS, MAX_ATTACHMENT_BYTES, MAX_ATTACHMENTS

# Who each role may send to, and how each choice is worded on the form.
ADMIN_TARGETS = (AnnouncementTarget.ALL_SCHOOL, AnnouncementTarget.SPECIFIC_GRADES)
TEACHER_TARGETS = (AnnouncementTarget.ALL_TEACHER_CLASSES, AnnouncementTarget.SPECIFIC_CLASS)
TARGET_LABELS = {
    AnnouncementTarget.ALL_SCHOOL: "Everyone",
    AnnouncementTarget.SPECIFIC_GRADES: "Specific grades",
    AnnouncementTarget.ALL_TEACHER_CLASSES: "All of my classes",
    AnnouncementTarget.SPECIFIC_CLASS: "One of my classes",
}


def _int_or_none(value):
    """Coerce for the class picker: an empty or junk value becomes None instead of an error,
    so the field only complains when a class is actually needed (see validate_class_id)."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


class AnnouncementForm(FlaskForm):
    title = StringField("Title", filters=[lambda s: s.strip() if s else s],
                        validators=[DataRequired(), Length(max=64)])
    event_date = DateField("Event date", default=date.today, validators=[DataRequired()])

    # A plain textarea, so the form works without JavaScript. The rich-text
    # editor script replaces it and writes its HTML back into it. The filter
    # sanitizes it as soon as it's read, so form.content.data is never raw HTML.
    content = TextAreaField("Message", filters=[clean_html])

    # Choices are set per user in __init__. coerce turns the submitted string
    # back into the enum, so form.target.data is an AnnouncementTarget.
    target = RadioField("Who should receive this?", coerce=AnnouncementTarget,
                        validators=[InputRequired(message="Choose who should receive this.")])

    # Only required for some targets, so the built-in "must be one of the choices"
    # check is off and validate_class_id() does it instead.
    class_id = SelectField("Class", coerce=_int_or_none, validate_choice=False)

    # An empty list passes the built-in choice check, so it stays on: any grade
    # outside GRADE_LABELS is rejected. validate_grades() requires at least one.
    grades = SelectMultipleField("Grades", coerce=int,
                                 widget=ListWidget(prefix_label=False), option_widget=CheckboxInput())

    # Optional. Empty file inputs are dropped, so data is a list of FileStorage or None.
    attachments = MultipleFileField("Attachments", validators=[
        FileAllowed(ALLOWED_EXTENSIONS,
                    message=f"Allowed file types: {', '.join(ALLOWED_EXTENSIONS)}."),
        FileSize(MAX_ATTACHMENT_BYTES,
                 message=f"Each file must be {MAX_ATTACHMENT_BYTES // (1024 * 1024)} MB or smaller."),
    ])

    def __init__(self, *args, is_admin: bool, classes: Iterable[SchoolClass], **kwargs):
        super().__init__(*args, **kwargs)
        targets = ADMIN_TARGETS if is_admin else TEACHER_TARGETS
        self.target.choices = [(t.value, TARGET_LABELS[t]) for t in targets]
        # Pre-select the broadest audience on a fresh form. Safe on POST too:
        # InputRequired checks what was actually submitted, not this default.
        if self.target.data is None:
            self.target.data = targets[0]
        self.class_id.choices = [(c.id, c.name) for c in classes]
        self.grades.choices = list(GRADE_LABELS.items())

    # WTForms runs validate_<fieldname> methods automatically, after the field's own validators.
    def validate_content(self, field):
        if not html_has_text(field.data):
            raise ValidationError("Write a message.")

    def validate_class_id(self, field):
        if self.target.data != AnnouncementTarget.SPECIFIC_CLASS:
            return
        allowed = {value for value, _label in self.class_id.choices}
        if field.data not in allowed:
            raise ValidationError("Choose one of your classes.")

    def validate_grades(self, field):
        if self.target.data == AnnouncementTarget.SPECIFIC_GRADES and not field.data:
            raise ValidationError("Choose at least one grade.")

    def validate_attachments(self, field):
        if field.data and len(field.data) > MAX_ATTACHMENTS:
            raise ValidationError(f"You can attach up to {MAX_ATTACHMENTS} files.")
