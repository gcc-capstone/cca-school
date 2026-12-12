"""Uploaded announcement attachments: limits, and saving/deleting the files.

Files are stored in app.config["UPLOAD_FOLDER"] under random names
(<uuid>.<ext>). The original filename is kept only in the database, for
display and as the download name.
"""

import re
from collections.abc import Iterable
from pathlib import Path
from uuid import uuid4

from werkzeug.datastructures import FileStorage

from .models.announcement_models import Attachment

MAX_ATTACHMENTS = 5
MAX_ATTACHMENT_BYTES = 10 * 1024 * 1024  # 10 MB per file

# No SVG: it can contain <script>, which would run on our domain if opened.
ALLOWED_EXTENSIONS = ("pdf", "png", "jpg", "jpeg", "gif", "webp", "doc", "docx", "xls", "xlsx")
IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}  # shown inline; the rest are "file"
MAX_NAME_LENGTH = 255  # Attachment.name column size

# Werkzeug rejects any request larger than this with 413 before our code runs.
# Room for every attachment at full size, plus 1 MB for the other form fields.
MAX_REQUEST_BYTES = MAX_ATTACHMENTS * MAX_ATTACHMENT_BYTES + 1024 * 1024


def _extension(filename: str) -> str:
    """"Report.Final.PDF" -> "pdf"; no dot -> ""."""
    return filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


def display_name(filename: str | None) -> str:
    """The original filename, made safe to store and show: any folder part is
    dropped (some browsers send C:\\Users\\...\\file.pdf) and it fits the column.
    Spaces and non-English characters are kept, since this never touches the disk."""
    name = re.split(r"[\\/]", filename or "")[-1].strip() or "attachment"
    if len(name) <= MAX_NAME_LENGTH:
        return name
    # Too long: shorten the part before the extension, so "report.pdf" stays a .pdf.
    stem, dot, ext = name.rpartition(".")
    if not dot or len(ext) > 10:  # no real extension to keep
        return name[:MAX_NAME_LENGTH]
    return stem[:MAX_NAME_LENGTH - len(ext) - 1] + "." + ext


def save_attachment(file: FileStorage, upload_dir: Path) -> Attachment:
    """Write one uploaded file into upload_dir and return an (unsaved) Attachment for it.

    The form has already checked the type and size; the extension is checked
    again here so this function is safe even if it's called from somewhere else.
    """
    ext = _extension(file.filename or "")
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError(f"File type not allowed: {file.filename!r}")

    stored_name = f"{uuid4().hex}.{ext}"
    path = upload_dir / stored_name
    file.save(path)

    return Attachment(
        kind="image" if ext in IMAGE_EXTENSIONS else "file",
        file_path=stored_name,  # relative to upload_dir, so the folder can move
        size=path.stat().st_size,
        name=display_name(file.filename),
    )


def delete_attachment_files(attachments: Iterable[Attachment], upload_dir: Path) -> None:
    """Remove these attachments' files from disk. Used to undo save_attachment()
    when the database save fails, and when an announcement is deleted."""
    for attachment in attachments:
        (upload_dir / attachment.file_path).unlink(missing_ok=True)
