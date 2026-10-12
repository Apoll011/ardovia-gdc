"""
fountain2pdf/parser.py
Fountain file parsing using screenplain as the backend.

Handles:
  - .fountain and .fountain.md extensions
  - Title page metadata
  - Sections (all levels) with synopses
  - Sluglines, Action, Dialog, Transitions, PageBreaks
  - Inline notes (stripped or preserved per config)
"""
from __future__ import annotations

import re
from io import StringIO
from typing import Any

from screenplain.parsers import fountain as sp_fountain
from screenplain import types as sp_types

from .richtext import rich_to_html, richstring_to_plain


# ---------------------------------------------------------------------------
# Structured element types
# ---------------------------------------------------------------------------

class TitlePage:
    def __init__(self, metadata: dict[str, list[str]]) -> None:
        self.metadata = metadata


class Section:
    def __init__(self, text: str, level: int, synopsis: str | None = None) -> None:
        self.text = text          # plain text heading
        self.level = level
        self.synopsis = synopsis  # plain text synopsis (or None)


class Slug:
    """Scene heading."""
    def __init__(self, text_html: str, scene_number: str | None = None) -> None:
        self.text_html = text_html
        self.scene_number = scene_number


class Action:
    def __init__(self, lines_html: list[str], centered: bool = False) -> None:
        self.lines_html = lines_html
        self.centered = centered


class Dialog:
    def __init__(
        self,
        character_html: str,
        blocks: list[tuple[bool, str]],  # (is_parenthetical, html_text)
        dual: bool = False
    ) -> None:
        self.character_html = character_html
        self.blocks = blocks
        self.dual = dual


class Transition:
    def __init__(self, text_html: str) -> None:
        self.text_html = text_html


class PageBreak:
    pass


# ---------------------------------------------------------------------------
# Note pattern (Fountain inline notes [[...]])
# ---------------------------------------------------------------------------
_NOTE_RE = re.compile(r'\[\[.*?\]\]', re.DOTALL)


def _strip_notes(text: str) -> str:
    return _NOTE_RE.sub('', text).strip()


# ---------------------------------------------------------------------------
# Pre-processing: strip Markdown-style front matter & notes
# ---------------------------------------------------------------------------
def _preprocess(source: str, show_notes: bool) -> str:
    """
    Prepare raw .fountain.md content for screenplain:
    - If show_notes is False, strip [[inline notes]]
    - Screenplain handles Fountain title pages natively; no extra stripping needed.
    """
    if not show_notes:
        source = _NOTE_RE.sub('', source)
    return source


# ---------------------------------------------------------------------------
# Main parse entry point
# ---------------------------------------------------------------------------
def parse_file(path: str, config: dict[str, Any]) -> list[Any]:
    """
    Parse a .fountain / .fountain.md file and return a structured list of
    element objects suitable for HTML rendering.

    Returns list starting with TitlePage (if present), followed by screenplay
    elements.
    """
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()

    show_notes = config.get("showNotes", False)
    preprocessed = _preprocess(raw, show_notes)

    result = sp_fountain.parse(StringIO(preprocessed))

    elements: list[Any] = []

    # Title page
    if result.title_page:
        elements.append(TitlePage(result.title_page))
    # NOTE: No explicit PageBreak here — the Fountain "===" separator already
    # produces a PageBreak via screenplain, and render_html()'s skip_next_pb
    # mechanism suppresses it so the cover's own page-break-after handles paging.

    # Body elements
    show_sections = config.get("showSections", True)
    show_synopses = config.get("showSynopses", True)

    for para in result.paragraphs:
        if isinstance(para, sp_types.PageBreak):
            elements.append(PageBreak())

        elif isinstance(para, sp_types.Section):
            if not show_sections:
                continue
            heading_plain = richstring_to_plain(para.text)
            synopsis = para.synopsis if (show_synopses and para.synopsis) else None
            elements.append(Section(heading_plain, para.level, synopsis))

        elif isinstance(para, sp_types.Slug):
            text_html = rich_to_html(para.line)
            scene_num = para.scene_number
            elements.append(Slug(text_html, scene_num))

        elif isinstance(para, sp_types.Action):
            lines_html = [rich_to_html(line) for line in para.lines]
            # Detect centred action: screenplain stores centered as attribute
            centered = getattr(para, 'centered', False)
            if lines_html:
                elements.append(Action(lines_html, centered))

        elif isinstance(para, sp_types.Dialog):
            char_html = rich_to_html(para.character)
            blocks: list[tuple[bool, str]] = []
            for is_paren, line in para.blocks:
                blocks.append((is_paren, rich_to_html(line)))
            dual = getattr(para, 'dual', False)
            if char_html:
                elements.append(Dialog(char_html, blocks, dual))

        elif isinstance(para, sp_types.Transition):
            text_html = rich_to_html(para.line)
            elements.append(Transition(text_html))

    return elements
