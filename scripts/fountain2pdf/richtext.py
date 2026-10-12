"""
fountain2pdf/richtext.py
Utilities for converting screenplain RichString objects to HTML.
"""
from __future__ import annotations

try:
    from screenplain.richstring import RichString, Bold, Italic, Underline, plain
    _HAS_RICHSTRING = True
except ImportError:
    _HAS_RICHSTRING = False


def rich_to_html(text) -> str:
    """
    Convert a screenplain RichString (or plain str) into safe HTML.

    Supports:
     - Bold      → <strong>
     - Italic    → <em>
     - Underline → <u>
     - Nested combinations
     - Unicode passthrough
    """
    if text is None:
        return ""

    if isinstance(text, str):
        return _escape(text)

    # RichString has a to_html() method but it emits <span> with classes.
    # We convert to semantic HTML directly from segments instead.
    if _HAS_RICHSTRING and isinstance(text, RichString):
        return _richstring_to_html(text)

    return _escape(str(text))


def _escape(s: str) -> str:
    """HTML-escape a plain string."""
    return (
        s.replace("&", "&amp;")
         .replace("<", "&lt;")
         .replace(">", "&gt;")
         .replace('"', "&quot;")
    )


def _richstring_to_html(rs: RichString) -> str:
    """Render a RichString by examining its segments."""
    parts: list[str] = []
    for segment in rs.segments:
        text = _escape(segment.text)

        # Detect style flags — screenplain uses isinstance checks.
        # We apply from outermost to innermost.
        is_bold = _HAS_RICHSTRING and isinstance(segment, Bold)
        is_italic = _HAS_RICHSTRING and isinstance(segment, Italic)
        is_underline = _HAS_RICHSTRING and isinstance(segment, Underline)

        # Bold-Italic compound types inherit from both in screenplain
        if is_bold and is_italic:
            text = f"<strong><em>{text}</em></strong>"
        elif is_bold:
            text = f"<strong>{text}</strong>"
        elif is_italic:
            text = f"<em>{text}</em>"
        if is_underline:
            text = f"<u>{text}</u>"

        parts.append(text)

    return "".join(parts)


def richstring_to_plain(text) -> str:
    """Extract plain text from a RichString (for e.g. character names)."""
    if text is None:
        return ""
    if isinstance(text, str):
        return text
    if _HAS_RICHSTRING and isinstance(text, RichString):
        return "".join(seg.text for seg in text.segments)
    return str(text)
