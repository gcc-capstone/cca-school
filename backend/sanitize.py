"""Cleaning HTML from the rich-text editor before it is stored.

Announcement bodies are rendered with `| safe`, so anything stored here runs
in every reader's browser. We keep only what the editor's toolbar can make
(an allowlist) and remove everything else, including scripts, event handlers,
styles, images and javascript: links.
"""

import html

import nh3

ALLOWED_TAGS = {"p", "div", "br", "strong", "b", "em", "i", "u", "ul", "ol", "li", "a"}
ALLOWED_ATTRIBUTES = {"a": {"href"}}
ALLOWED_URL_SCHEMES = {"http", "https", "mailto"}


def clean_html(value: str | None) -> str:
    """Return `value` with every tag and attribute outside the allowlist removed.

    Links get rel="noopener noreferrer" so a linked page can't control ours.
    """
    if not value:
        return ""
    return nh3.clean(
        value,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        url_schemes=ALLOWED_URL_SCHEMES,
        link_rel="noopener noreferrer",
    )


def html_has_text(value: str | None) -> bool:
    """True if the HTML shows any visible text. Catches an editor that looks
    empty but still sends markup like "<p><br></p>" or "&nbsp;"."""
    if not value:
        return False
    text = html.unescape(nh3.clean(value, tags=set()))  # strip every tag, then decode &nbsp; etc.
    return text.strip() != ""
