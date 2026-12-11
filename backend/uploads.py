"""Limits for uploaded announcement attachments.

The file-saving helpers will live here too, so the form, the route and the
app config all read the same numbers.
"""

MAX_ATTACHMENTS = 5
MAX_ATTACHMENT_BYTES = 10 * 1024 * 1024  # 10 MB per file

# No SVG: it can contain <script>, which would run on our domain if opened.
ALLOWED_EXTENSIONS = ("pdf", "png", "jpg", "jpeg", "gif", "webp", "doc", "docx", "xls", "xlsx")

# Werkzeug rejects any request larger than this with 413 before our code runs.
# Room for every attachment at full size, plus 1 MB for the other form fields.
MAX_REQUEST_BYTES = MAX_ATTACHMENTS * MAX_ATTACHMENT_BYTES + 1024 * 1024
