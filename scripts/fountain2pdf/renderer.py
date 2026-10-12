"""
fountain2pdf/renderer.py
HTML generation from structured screenplay elements.
"""

from __future__ import annotations

import html
import os
from typing import Any

from .parser import TitlePage, Section, Slug, Action, Dialog, Transition, PageBreak

import re as _re

# ---------------------------------------------------------------------------
# Load cover background from book-style.css (single source of truth)
# ---------------------------------------------------------------------------


def _load_cover_bg_from_book_style() -> str:
    """
    Read the .cover-page::before background value directly from
    configs/book-style.css so both the world-bible and screenplay
    covers stay in sync automatically.
    Returns the full 'background: url(...) ...' declaration string,
    or an empty string if the file is not found.
    """
    pkg_dir = os.path.dirname(__file__)
    css_path = os.path.normpath(
        os.path.join(pkg_dir, "..", "..", "configs", "book-style.css")
    )
    if not os.path.isfile(css_path):
        return ""
    with open(css_path, encoding="utf-8") as fh:
        css = fh.read()
    # Extract the ::before block
    m = _re.search(r"\.cover-page::before\s*\{([^}]*)\}", css, _re.DOTALL)
    if not m:
        return ""
    block = m.group(1)
    # Pull out just the background property value (url(...) + radial-gradient)
    bg_m = _re.search(r"background:\s*(.*?);", block, _re.DOTALL)
    if not bg_m:
        return ""
    return bg_m.group(1).strip()


_COVER_BG_CSS = _load_cover_bg_from_book_style()

# ---------------------------------------------------------------------------
# SVG assets (inlined — no external dependencies)
# ---------------------------------------------------------------------------

# Star-field + Seven Gifts constellation + meteor trail + dark vignette
_SVG_COVER_BG = (
    "data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20"
    "viewBox%3D%220%200%20210%20297%22%20preserveAspectRatio%3D%22none%22%3E%20"
    "%3Cdefs%3E%20"
    "%3ClinearGradient%20id%3D%22trail%22%20gradientUnits%3D%22userSpaceOnUse%22%20x1%3D%22214%22%20y1%3D%22-6%22%20x2%3D%22141%22%20y2%3D%2252%22%3E%20"
    "%3Cstop%20offset%3D%220%22%20stop-color%3D%22%23e8c37a%22%20stop-opacity%3D%220%22%2F%3E%20"
    "%3Cstop%20offset%3D%220.7%22%20stop-color%3D%22%23f2c98a%22%20stop-opacity%3D%220.55%22%2F%3E%20"
    "%3Cstop%20offset%3D%221%22%20stop-color%3D%22%23fff3d6%22%20stop-opacity%3D%221%22%2F%3E%20"
    "%3C%2FlinearGradient%3E%20"
    "%3CradialGradient%20id%3D%22head%22%3E%3Cstop%20offset%3D%220%22%20stop-color%3D%22%23ffe9b8%22%20stop-opacity%3D%220.9%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%23e2662f%22%20stop-opacity%3D%220%22%2F%3E%3C%2FradialGradient%3E%20"
    "%3CradialGradient%20id%3D%22dead%22%20x1%3D%220%22%20y1%3D%221%22%20r%3D%221%22%3E%3Cstop%20offset%3D%220%22%20stop-color%3D%22%2305070b%22%20stop-opacity%3D%220%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%2305070b%22%20stop-opacity%3D%220.82%22%2F%3E%3C%2FradialGradient%3E%20"
    "%3C%2Fdefs%3E%20"
    # Stars
    "%3Ccircle%20cx%3D%2295.8%22%20cy%3D%22165.3%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.45%22%2F%3E"
    "%3Ccircle%20cx%3D%22173.9%22%20cy%3D%2261.4%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.55%22%2F%3E"
    "%3Ccircle%20cx%3D%22161.8%22%20cy%3D%2234.4%22%20r%3D%220.2%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.28%22%2F%3E"
    "%3Ccircle%20cx%3D%2284.9%22%20cy%3D%22135.3%22%20r%3D%220.15%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.54%22%2F%3E"
    "%3Ccircle%20cx%3D%22169.4%22%20cy%3D%2225.7%22%20r%3D%220.12%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.30%22%2F%3E"
    "%3Ccircle%20cx%3D%2254.9%22%20cy%3D%2216.5%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.38%22%2F%3E"
    "%3Ccircle%20cx%3D%22122.6%22%20cy%3D%2262.9%22%20r%3D%220.15%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.55%22%2F%3E"
    "%3Ccircle%20cx%3D%22105.0%22%20cy%3D%22194.1%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.56%22%2F%3E"
    "%3Ccircle%20cx%3D%2286.9%22%20cy%3D%22162.9%22%20r%3D%220.12%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.59%22%2F%3E"
    "%3Ccircle%20cx%3D%2269.2%22%20cy%3D%2272.5%22%20r%3D%220.2%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.22%22%2F%3E"
    "%3Ccircle%20cx%3D%22117.2%22%20cy%3D%2238.3%22%20r%3D%220.12%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.67%22%2F%3E"
    "%3Ccircle%20cx%3D%22187.8%22%20cy%3D%2222.7%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.74%22%2F%3E"
    "%3Ccircle%20cx%3D%2285.1%22%20cy%3D%2228.5%22%20r%3D%220.15%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.63%22%2F%3E"
    "%3Ccircle%20cx%3D%2227.6%22%20cy%3D%2224.8%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.30%22%2F%3E"
    "%3Ccircle%20cx%3D%22116.5%22%20cy%3D%22133.7%22%20r%3D%220.15%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.74%22%2F%3E"
    "%3Ccircle%20cx%3D%22157.3%22%20cy%3D%22125.8%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.26%22%2F%3E"
    "%3Ccircle%20cx%3D%2289.6%22%20cy%3D%2267.8%22%20r%3D%220.2%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.68%22%2F%3E"
    "%3Ccircle%20cx%3D%22185.5%22%20cy%3D%22106.9%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.70%22%2F%3E"
    "%3Ccircle%20cx%3D%22119.1%22%20cy%3D%22183.6%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.41%22%2F%3E"
    "%3Ccircle%20cx%3D%22130.0%22%20cy%3D%22163.7%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.69%22%2F%3E"
    "%3Ccircle%20cx%3D%22107.4%22%20cy%3D%2279.7%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.34%22%2F%3E"
    "%3Ccircle%20cx%3D%22154.2%22%20cy%3D%22104.2%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.47%22%2F%3E"
    "%3Ccircle%20cx%3D%2280.1%22%20cy%3D%22135.4%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.66%22%2F%3E"
    "%3Ccircle%20cx%3D%2299.4%22%20cy%3D%22268.1%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.41%22%2F%3E"
    "%3Ccircle%20cx%3D%22150.6%22%20cy%3D%22171.2%22%20r%3D%220.28%22%20fill%3D%22%23e9dcc0%22%20opacity%3D%220.45%22%2F%3E"
    # Constellation ring + heptagram lines
    "%3Ccircle%20cx%3D%22105%22%20cy%3D%22132%22%20r%3D%2264%22%20fill%3D%22none%22%20stroke%3D%22%23b89355%22%20stroke-width%3D%220.22%22%20stroke-dasharray%3D%220.8%201.6%22%20opacity%3D%220.45%22%2F%3E"
    "%3Ccircle%20cx%3D%22105%22%20cy%3D%22132%22%20r%3D%2255%22%20fill%3D%22none%22%20stroke%3D%22%23b89355%22%20stroke-width%3D%220.15%22%20opacity%3D%220.18%22%2F%3E"
    "%3Cg%20stroke%3D%22%23b89355%22%20stroke-width%3D%220.2%22%20opacity%3D%220.38%22%3E"
    "%3Cline%20x1%3D%22105.00%22%20y1%3D%2268.00%22%20x2%3D%22132.77%22%20y2%3D%22189.66%22%2F%3E"
    "%3Cline%20x1%3D%22155.04%22%20y1%3D%2292.10%22%20x2%3D%2277.23%22%20y2%3D%22189.66%22%2F%3E"
    "%3Cline%20x1%3D%22167.40%22%20y1%3D%22146.24%22%20x2%3D%2242.60%22%20y2%3D%22146.24%22%2F%3E"
    "%3Cline%20x1%3D%22132.77%22%20y1%3D%22189.66%22%20x2%3D%2254.96%22%20y2%3D%2292.10%22%2F%3E"
    "%3Cline%20x1%3D%2277.23%22%20y1%3D%22189.66%22%20x2%3D%22105.00%22%20y2%3D%2268.00%22%2F%3E"
    "%3Cline%20x1%3D%2242.60%22%20y1%3D%22146.24%22%20x2%3D%22155.04%22%20y2%3D%2292.10%22%2F%3E"
    "%3Cline%20x1%3D%2254.96%22%20y1%3D%2292.10%22%20x2%3D%22167.40%22%20y2%3D%22146.24%22%2F%3E"
    "%3C%2Fg%3E"
    # Seven gift nodes
    "%3Ccircle%20cx%3D%22105.00%22%20cy%3D%2268.00%22%20r%3D%224.2%22%20fill%3D%22%23e2662f%22%20opacity%3D%220.13%22%2F%3E%3Ccircle%20cx%3D%22105.00%22%20cy%3D%2268.00%22%20r%3D%222.6%22%20fill%3D%22none%22%20stroke%3D%22%23e2662f%22%20stroke-width%3D%220.25%22%20opacity%3D%220.8%22%2F%3E%3Ccircle%20cx%3D%22105.00%22%20cy%3D%2268.00%22%20r%3D%221.05%22%20fill%3D%22%23e2662f%22%2F%3E"
    "%3Ccircle%20cx%3D%22155.04%22%20cy%3D%2292.10%22%20r%3D%224.2%22%20fill%3D%22%23c08a56%22%20opacity%3D%220.13%22%2F%3E%3Ccircle%20cx%3D%22155.04%22%20cy%3D%2292.10%22%20r%3D%222.6%22%20fill%3D%22none%22%20stroke%3D%22%23c08a56%22%20stroke-width%3D%220.25%22%20opacity%3D%220.8%22%2F%3E%3Ccircle%20cx%3D%22155.04%22%20cy%3D%2292.10%22%20r%3D%221.05%22%20fill%3D%22%23c08a56%22%2F%3E"
    "%3Ccircle%20cx%3D%22167.40%22%20cy%3D%22146.24%22%20r%3D%224.2%22%20fill%3D%22%2335a6c4%22%20opacity%3D%220.13%22%2F%3E%3Ccircle%20cx%3D%22167.40%22%20cy%3D%22146.24%22%20r%3D%222.6%22%20fill%3D%22none%22%20stroke%3D%22%2335a6c4%22%20stroke-width%3D%220.25%22%20opacity%3D%220.8%22%2F%3E%3Ccircle%20cx%3D%22167.40%22%20cy%3D%22146.24%22%20r%3D%221.05%22%20fill%3D%22%2335a6c4%22%2F%3E"
    "%3Ccircle%20cx%3D%22132.77%22%20cy%3D%22189.66%22%20r%3D%224.2%22%20fill%3D%22%23a9cde6%22%20opacity%3D%220.13%22%2F%3E%3Ccircle%20cx%3D%22132.77%22%20cy%3D%22189.66%22%20r%3D%222.6%22%20fill%3D%22none%22%20stroke%3D%22%23a9cde6%22%20stroke-width%3D%220.25%22%20opacity%3D%220.8%22%2F%3E%3Ccircle%20cx%3D%22132.77%22%20cy%3D%22189.66%22%20r%3D%221.05%22%20fill%3D%22%23a9cde6%22%2F%3E"
    "%3Ccircle%20cx%3D%2277.23%22%20cy%3D%22189.66%22%20r%3D%224.2%22%20fill%3D%22%238f7ddb%22%20opacity%3D%220.13%22%2F%3E%3Ccircle%20cx%3D%2277.23%22%20cy%3D%22189.66%22%20r%3D%222.6%22%20fill%3D%22none%22%20stroke%3D%22%238f7ddb%22%20stroke-width%3D%220.25%22%20opacity%3D%220.8%22%2F%3E%3Ccircle%20cx%3D%2277.23%22%20cy%3D%22189.66%22%20r%3D%221.05%22%20fill%3D%22%238f7ddb%22%2F%3E"
    "%3Ccircle%20cx%3D%2242.60%22%20cy%3D%22146.24%22%20r%3D%224.2%22%20fill%3D%22%235db36f%22%20opacity%3D%220.13%22%2F%3E%3Ccircle%20cx%3D%2242.60%22%20cy%3D%22146.24%22%20r%3D%222.6%22%20fill%3D%22none%22%20stroke%3D%22%235db36f%22%20stroke-width%3D%220.25%22%20opacity%3D%220.8%22%2F%3E%3Ccircle%20cx%3D%2242.60%22%20cy%3D%22146.24%22%20r%3D%221.05%22%20fill%3D%22%235db36f%22%2F%3E"
    "%3Ccircle%20cx%3D%2254.96%22%20cy%3D%2292.10%22%20r%3D%224.2%22%20fill%3D%22%23d3c6ec%22%20opacity%3D%220.13%22%2F%3E%3Ccircle%20cx%3D%2254.96%22%20cy%3D%2292.10%22%20r%3D%222.6%22%20fill%3D%22none%22%20stroke%3D%22%23d3c6ec%22%20stroke-width%3D%220.25%22%20opacity%3D%220.8%22%2F%3E%3Ccircle%20cx%3D%2254.96%22%20cy%3D%2292.10%22%20r%3D%221.05%22%20fill%3D%22%23d3c6ec%22%2F%3E"
    # Meteor trail
    "%3Cpath%20d%3D%22M214%20-6%20L141%2052%22%20stroke%3D%22url(%23trail)%22%20stroke-width%3D%223.2%22%20stroke-linecap%3D%22round%22%20opacity%3D%220.16%22%2F%3E"
    "%3Cpath%20d%3D%22M214%20-6%20L141%2052%22%20stroke%3D%22url(%23trail)%22%20stroke-width%3D%220.9%22%20stroke-linecap%3D%22round%22%2F%3E"
    "%3Ccircle%20cx%3D%22141%22%20cy%3D%2252%22%20r%3D%228%22%20fill%3D%22url(%23head)%22%2F%3E"
    "%3Ccircle%20cx%3D%22141%22%20cy%3D%2252%22%20r%3D%221.3%22%20fill%3D%22%23fff6dc%22%2F%3E"
    # Bottom vignette
    "%3Crect%20x%3D%220%22%20y%3D%22205%22%20width%3D%22210%22%20height%3D%2292%22%20fill%3D%22url(%23dead)%22%2F%3E"
    "%3C%2Fsvg%3E"
)

# Gem corner ornament SVG (top-left) — rotated for each corner
_SVG_CORNER_TL = (
    "data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2040%2040%22%3E"
    "%3Cg%20transform%3D%22translate(0%200)%20scale(1%201)%22%20fill%3D%22none%22%20stroke%3D%22%23b89355%22%20stroke-width%3D%221%22%3E"
    "%3Cpath%20d%3D%22M0%2012%20V0%20H12%22%20stroke-width%3D%222.4%22%2F%3E"
    "%3Cpath%20d%3D%22M5%2030%20V5%20H30%22%20opacity%3D%220.75%22%2F%3E"
    "%3Cpath%20d%3D%22M9%2022%20V9%20H22%22%20opacity%3D%220.4%22%2F%3E"
    "%3Crect%20x%3D%222.5%22%20y%3D%222.5%22%20width%3D%225%22%20height%3D%225%22%20fill%3D%22%230d121a%22%20transform%3D%22rotate(45%205%205)%22%2F%3E"
    "%3Ccircle%20cx%3D%2230%22%20cy%3D%225%22%20r%3D%221.1%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3Ccircle%20cx%3D%225%22%20cy%3D%2230%22%20r%3D%221.1%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3C%2Fg%3E%3C%2Fsvg%3E"
)
_SVG_CORNER_TR = (
    "data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2040%2040%22%3E"
    "%3Cg%20transform%3D%22translate(40%200)%20scale(-1%201)%22%20fill%3D%22none%22%20stroke%3D%22%23b89355%22%20stroke-width%3D%221%22%3E"
    "%3Cpath%20d%3D%22M0%2012%20V0%20H12%22%20stroke-width%3D%222.4%22%2F%3E"
    "%3Cpath%20d%3D%22M5%2030%20V5%20H30%22%20opacity%3D%220.75%22%2F%3E"
    "%3Cpath%20d%3D%22M9%2022%20V9%20H22%22%20opacity%3D%220.4%22%2F%3E"
    "%3Crect%20x%3D%222.5%22%20y%3D%222.5%22%20width%3D%225%22%20height%3D%225%22%20fill%3D%22%230d121a%22%20transform%3D%22rotate(45%205%205)%22%2F%3E"
    "%3Ccircle%20cx%3D%2230%22%20cy%3D%225%22%20r%3D%221.1%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3Ccircle%20cx%3D%225%22%20cy%3D%2230%22%20r%3D%221.1%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3C%2Fg%3E%3C%2Fsvg%3E"
)
_SVG_CORNER_BL = (
    "data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2040%2040%22%3E"
    "%3Cg%20transform%3D%22translate(0%2040)%20scale(1%20-1)%22%20fill%3D%22none%22%20stroke%3D%22%23b89355%22%20stroke-width%3D%221%22%3E"
    "%3Cpath%20d%3D%22M0%2012%20V0%20H12%22%20stroke-width%3D%222.4%22%2F%3E"
    "%3Cpath%20d%3D%22M5%2030%20V5%20H30%22%20opacity%3D%220.75%22%2F%3E"
    "%3Cpath%20d%3D%22M9%2022%20V9%20H22%22%20opacity%3D%220.4%22%2F%3E"
    "%3Crect%20x%3D%222.5%22%20y%3D%222.5%22%20width%3D%225%22%20height%3D%225%22%20fill%3D%22%230d121a%22%20transform%3D%22rotate(45%205%205)%22%2F%3E"
    "%3Ccircle%20cx%3D%2230%22%20cy%3D%225%22%20r%3D%221.1%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3Ccircle%20cx%3D%225%22%20cy%3D%2230%22%20r%3D%221.1%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3C%2Fg%3E%3C%2Fsvg%3E"
)
_SVG_CORNER_BR = (
    "data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2040%2040%22%3E"
    "%3Cg%20transform%3D%22translate(40%2040)%20scale(-1%20-1)%22%20fill%3D%22none%22%20stroke%3D%22%23b89355%22%20stroke-width%3D%221%22%3E"
    "%3Cpath%20d%3D%22M0%2012%20V0%20H12%22%20stroke-width%3D%222.4%22%2F%3E"
    "%3Cpath%20d%3D%22M5%2030%20V5%20H30%22%20opacity%3D%220.75%22%2F%3E"
    "%3Cpath%20d%3D%22M9%2022%20V9%20H22%22%20opacity%3D%220.4%22%2F%3E"
    "%3Crect%20x%3D%222.5%22%20y%3D%222.5%22%20width%3D%225%22%20height%3D%225%22%20fill%3D%22%230d121a%22%20transform%3D%22rotate(45%205%205)%22%2F%3E"
    "%3Ccircle%20cx%3D%2230%22%20cy%3D%225%22%20r%3D%221.1%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3Ccircle%20cx%3D%225%22%20cy%3D%2230%22%20r%3D%221.1%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3C%2Fg%3E%3C%2Fsvg%3E"
)

# Sigil rule: ——— ◆ ———
_SVG_SIGIL = (
    "data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%20124%2012%22%20fill%3D%22none%22%20stroke%3D%22%23b89355%22%20stroke-width%3D%220.7%22%3E"
    "%3Cpath%20d%3D%22M0%206%20H48%22%2F%3E%3Cpath%20d%3D%22M76%206%20H124%22%2F%3E"
    "%3Crect%20x%3D%2257%22%20y%3D%221.5%22%20width%3D%229%22%20height%3D%229%22%20transform%3D%22rotate(45%2061.5%206)%22%20fill%3D%22%230d121a%22%2F%3E"
    "%3Crect%20x%3D%2259.7%22%20y%3D%224.2%22%20width%3D%223.6%22%20height%3D%223.6%22%20transform%3D%22rotate(45%2061.5%206)%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3Ccircle%20cx%3D%2252%22%20cy%3D%226%22%20r%3D%221%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3Ccircle%20cx%3D%2271%22%20cy%3D%226%22%20r%3D%221%22%20fill%3D%22%23b89355%22%20stroke%3D%22none%22%2F%3E"
    "%3C%2Fsvg%3E"
)


# ---------------------------------------------------------------------------
# Font face CSS
# ---------------------------------------------------------------------------


def _font_face_css(config: dict[str, Any]) -> str:
    pkg_dir = os.path.dirname(__file__)
    fonts_dir = os.path.normpath(os.path.join(pkg_dir, "..", "fonts"))
    font_name = config.get("font", "Courier Prime")

    declarations: list[str] = []
    variants = [
        ("CourierPrime-Regular.ttf", "normal", "normal"),
        ("CourierPrime-Bold.ttf", "bold", "normal"),
        ("CourierPrime-Italic.ttf", "normal", "italic"),
        ("CourierPrime-BoldItalic.ttf", "bold", "italic"),
    ]
    for filename, weight, style in variants:
        path = os.path.join(fonts_dir, filename)
        if os.path.isfile(path):
            declarations.append(
                f"@font-face {{\n"
                f'  font-family: "{font_name}";\n'
                f'  src: url("file://{path}") format("truetype");\n'
                f"  font-weight: {weight};\n"
                f"  font-style: {style};\n"
                f"}}\n"
            )
    return "\n".join(declarations)


def _pt(val: float | int) -> str:
    return f"{val}pt"


# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------


def build_css(config: dict[str, Any]) -> str:
    sp = config.get("spacing", {})
    sz = config.get("elementSizes", {})
    col = config.get("colours", {})
    font = config.get("font", "Courier Prime")
    fb = config.get("fontFallback", "Courier")
    fsize = config.get("fontSize", 12)
    margins = config.get("margins", {"top": 25, "bottom": 25, "left": 37, "right": 25})
    style = config.get("style", "cinematic")
    paper = config.get("paper", "A4").lower()

    page_size = "8.5in 11in" if paper in ("letter", "usletter") else "210mm 297mm"
    font_faces = _font_face_css(config)

    dl = config.get("dialogueLayout", {})
    char_left = f"{dl.get('characterIndent', 0.30) * 100:.1f}%"
    dia_left = f"{dl.get('dialogueLeft', 0.17) * 100:.1f}%"
    dia_right = f"{dl.get('dialogueRight', 0.75) * 100:.1f}%"
    par_left = f"{dl.get('parentheticalLeft', 0.22) * 100:.1f}%"
    par_right = f"{dl.get('parentheticalRight', 0.70) * 100:.1f}%"

    def sa(key, d=12):
        return _pt(sp.get(key, {}).get("after", d))

    def sb(key, d=0):
        return _pt(sp.get(key, {}).get("before", d))

    divider_rule = ""
    if config.get("sectionDivider", True) and style == "cinematic":
        divider_rule = (
            f"border-bottom: 1.5pt solid {col.get('sectionDivider', '#c8a96e')};"
        )

    return f"""
{font_faces}

/* ── Page ─────────────────────────────────────────────────── */
@page {{
    size: {page_size};
    margin-top:    {margins["top"]}mm;
    margin-bottom: {margins["bottom"]}mm;
    margin-left:   {margins["left"]}mm;
    margin-right:  {margins["right"]}mm;
    @top-right {{
        content: counter(page) ".";
        font-family: "{font}", {fb}, monospace;
        font-size: 10pt;
        color: {col.get("pageNumber", "#666")};
        padding-top: 6pt;
    }}
}}

/* Cover page: full-bleed, no header/footer, no body margins */
@page cover {{
    size: {page_size};
    margin: 0;
    @top-right   {{ content: normal; }}
    @bottom-center {{ content: normal; }}
}}

@page :first {{
    size: {page_size};
    margin: 0;
    @top-right   {{ content: normal; }}
    @bottom-center {{ content: normal; }}
}}

/* ── Base ──────────────────────────────────────────────────── */
html, body {{
    font-family: "{font}", {fb}, monospace;
    font-size: {fsize}pt;
    line-height: 1.0;
    color: {col.get("action", "#000")};
    background: {col.get("background", "#fff")};
    margin: 0; padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
}}

/* ── Cover page ────────────────────────────────────────────── */
.cover-page {{
    page: cover;
    page-break-after: always;
    break-after: page;
    position: relative;
    height: 275mm;
    margin: 0;
    padding: 11mm;
    overflow: hidden;
    color: #f4efe3;
    background: #080b11;
}}

/* art layer — copied from book-style.css ::before (single source of truth) */
.cover-page::before {{
    content: "";
    position: absolute;
    inset: 0;
    background: {
        _COVER_BG_CSS
        if _COVER_BG_CSS
        else "radial-gradient(ellipse 85% 60% at 50% 42%, #1d2736 0%, #0f1520 55%, #080b11 100%)"
    };
}}

.cover-outer {{
    position: relative;
    z-index: 1;
    box-sizing: border-box;
    width: 100%;
    height: 100%;
    padding: 3.5mm;
    border: 1.6pt solid #b89355;
}}

.cover-inner {{
    position: relative;
    box-sizing: border-box;
    width: 100%;
    height: 100%;
    padding: 12mm 10mm 10mm;
    border: 0.5pt solid rgba(184,147,85,0.5);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    align-items: center;
    text-align: center;
    background:
        url("{_SVG_CORNER_TL}") left  top    / 15mm no-repeat,
        url("{_SVG_CORNER_TR}") right top    / 15mm no-repeat,
        url("{_SVG_CORNER_BL}") left  bottom / 15mm no-repeat,
        url("{_SVG_CORNER_BR}") right bottom / 15mm no-repeat;
}}

.cover-badge {{
    font-size: 7.5pt;
    font-weight: bold;
    letter-spacing: 0.42em;
    text-indent: 0.42em;
    text-transform: uppercase;
    color: #c9a762;
    padding: 4pt 18pt;
    border-top: 0.5pt solid rgba(184,147,85,0.55);
    border-bottom: 0.5pt solid rgba(184,147,85,0.55);
}}

.cover-title-group {{
    margin: auto 0;
    width: 100%;
}}

.cover-supertitle {{
    font-size: 9pt;
    font-weight: bold;
    letter-spacing: 0.62em;
    text-indent: 0.62em;
    text-transform: uppercase;
    color: #dcc38a;
    margin-bottom: 12pt;
}}

.cover-title {{
    font-size: 42pt;
    font-weight: bold;
    letter-spacing: 0.06em;
    text-indent: 0.06em;
    text-transform: uppercase;
    color: #ecdcb2;
    line-height: 1.05;
    margin: 0;
    padding: 0;
}}

.cover-rule {{
    width: 44mm;
    height: 0.8pt;
    margin: 16pt auto 14pt;
    background: linear-gradient(90deg, transparent, #b89355 25%, #dcc38a 50%, #b89355 75%, transparent);
}}

.cover-subtitle {{
    font-size: 9.5pt;
    font-weight: bold;
    letter-spacing: 0.32em;
    text-indent: 0.32em;
    text-transform: uppercase;
    color: #ecdcb2;
    margin-top: 6pt;
}}

.cover-sigil {{
    width: 62mm;
    height: 6mm;
    margin: 8pt auto 10pt;
    background: url("{_SVG_SIGIL}") center / contain no-repeat;
}}

.cover-gifts {{
    list-style: none;
    display: flex;
    justify-content: center;
    gap: 8pt;
    margin: 8pt 0;
    padding: 0;
    flex-wrap: wrap;
}}
.cover-gifts li {{
    display: flex;
    align-items: center;
    gap: 4pt;
    font-size: 6pt;
    font-weight: bold;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: #a79d8c;
}}
.cover-gifts li::before {{
    content: "";
    width: 4.5pt;
    height: 4.5pt;
    background: var(--g, #b89355);
    transform: rotate(45deg);
    display: inline-block;
}}
.g-fire    {{ --g: #e2662f; }}
.g-earth   {{ --g: #c08a56; }}
.g-water   {{ --g: #35a6c4; }}
.g-air     {{ --g: #a9cde6; }}
.g-weather {{ --g: #8f7ddb; }}
.g-nature  {{ --g: #5db36f; }}
.g-light   {{ --g: #d3c6ec; }}

.cover-footer {{
    width: 100%;
    padding-top: 5mm;
    border-top: 0.5pt solid rgba(184,147,85,0.4);
    text-align: center;
}}
.cover-author {{
    font-size: 8.5pt;
    font-weight: bold;
    letter-spacing: 0.34em;
    text-indent: 0.34em;
    text-transform: uppercase;
    color: #e5d5be;
    margin-bottom: 4pt;
}}
.cover-edition {{
    font-size: 7pt;
    letter-spacing: 0.26em;
    text-indent: 0.26em;
    text-transform: uppercase;
    color: #8f8470;
}}

/* ── Scene heading ─────────────────────────────────────────── */
.scene-heading {{
    font-weight: bold;
    text-transform: uppercase;
    font-size: {sz.get("sceneHeading", "1.0em")};
    color: {col.get("sceneHeading", "#000")};
    margin-top:    {sb("sceneHeading", 24)};
    margin-bottom: {sa("sceneHeading", 10)};
    page-break-after: avoid;
    letter-spacing: 0.02em;
}}
.scene-number {{ float: right; font-weight: normal; }}

/* ── Action ────────────────────────────────────────────────── */
.action {{
    font-size: {sz.get("action", "1.0em")};
    color: {col.get("action", "#000")};
    margin-top: 0;
    margin-bottom: {sa("action", 12)};
    white-space: pre-wrap;
    word-wrap: break-word;
}}
.action.centered {{ text-align: center; }}

/* ── Dialogue ──────────────────────────────────────────────── */
.dialogue-block {{
    margin-top:    {sb("character", 18)};
    margin-bottom: {sa("dialogue", 14)};
    page-break-inside: avoid;
}}
.character {{
    text-transform: uppercase;
    font-weight: bold;
    font-size: {sz.get("character", "1.0em")};
    color: {col.get("character", "#000")};
    margin-left: {char_left};
    page-break-after: avoid;
}}
.dialogue {{
    font-size: {sz.get("dialogue", "1.0em")};
    color: {col.get("dialogue", "#000")};
    margin-left: {dia_left};
    margin-right: calc(100% - {dia_right});
    white-space: pre-wrap;
}}
.parenthetical {{
    font-style: italic;
    font-size: {sz.get("dialogue", "1.0em")};
    color: {col.get("dialogue", "#000")};
    margin-left: {par_left};
    margin-right: calc(100% - {par_right});
}}

/* ── Transition ────────────────────────────────────────────── */
.transition {{
    text-align: right;
    text-transform: uppercase;
    font-weight: bold;
    font-size: {sz.get("transition", "1.0em")};
    color: {col.get("transition", "#000")};
    margin-top:    {sb("transition", 18)};
    margin-bottom: {sa("transition", 12)};
    page-break-before: avoid;
}}

/* ── Sections ──────────────────────────────────────────────── */
.section {{ page-break-inside: avoid; page-break-after: avoid; }}

.section-1 {{
    font-size: {sz.get("section1", "1.35em")};
    font-weight: bold;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: {col.get("section1", "#1a1a2e")};
    margin-top:    {sb("section1", 40)};
    margin-bottom: 6pt;
    padding-bottom: 6pt;
    {divider_rule}
}}
.section-2 {{
    font-size: {sz.get("section2", "1.15em")};
    font-weight: bold;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: {col.get("section2", "#16213e")};
    margin-top:    {sb("section2", 28)};
    margin-bottom: {sa("section2", 12)};
}}
.section-3 {{
    font-size: {sz.get("section3", "1.05em")};
    font-weight: bold;
    color: {col.get("section3", "#0f3460")};
    margin-top:    {sb("section3", 20)};
    margin-bottom: {sa("section3", 8)};
}}

/* ── Synopsis ──────────────────────────────────────────────── */
.synopsis {{
    font-style: italic;
    font-size: {sz.get("synopsis", "0.9em")};
    color: {col.get("synopsis", "#5c5c7a")};
    margin-top:    {sb("synopsis", 2)};
    margin-bottom: {sa("synopsis", 20)};
    padding-left: 12pt;
    border-left: 2pt solid {col.get("synopsisBorder", "#c8a96e")};
    page-break-before: avoid;
}}

/* ── Page break ────────────────────────────────────────────── */
.page-break {{ page-break-after: always; height: 0; }}
"""


# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------


def _e(s: str) -> str:
    return html.escape(s, quote=False)


def _title_page_html(tp: TitlePage, config: dict[str, Any]) -> str:
    import re

    meta = tp.metadata

    title_raw = meta.get("Title", ["Untitled"])[0]
    title_clean = re.sub(r"[_*]+", "", title_raw).strip()

    # Split "THE KINGDOMS OF ARDOVIA" → supertitle: "THE KINGDOMS OF" + title: "ARDOVIA"
    # Heuristic: last word becomes the big title if multi-word
    words = title_clean.split()
    if len(words) >= 2:
        supertitle = " ".join(words[:-1])
        big_title = words[-1]
    else:
        supertitle = ""
        big_title = title_clean

    credit = meta.get("Credit", [""])[0]
    author = meta.get("Author", [""])[0]
    draft = meta.get("Draft date", meta.get("Draft", [""]))[0]
    version = meta.get("Version", [""])[0]

    edition_parts = [p for p in [draft, f"Version {version}" if version else ""] if p]
    edition = "  ·  ".join(edition_parts)

    gifts = [
        ("g-fire", "Fire"),
        ("g-earth", "Earth"),
        ("g-water", "Water"),
        ("g-air", "Air"),
        ("g-weather", "Weather"),
        ("g-nature", "Nature"),
        ("g-light", "Light"),
    ]
    gifts_html = "\n".join(f'<li class="{cls}">{name}</li>' for cls, name in gifts)

    return f"""<div class="cover-page">
  <div class="cover-outer">
    <div class="cover-inner">

      <div class="cover-badge">Cinematic Screenplay</div>

      <div class="cover-title-group">
        {f'<div class="cover-supertitle">{_e(supertitle)}</div>' if supertitle else ""}
        <div class="cover-title">{_e(big_title)}</div>
        <div class="cover-rule"></div>
        <div class="cover-subtitle">The Kingdoms of Ardóvia</div>
        <div class="cover-sigil"></div>
        <ul class="cover-gifts">{gifts_html}</ul>
      </div>

      <div class="cover-footer">
        {f'<div class="cover-author">{_e(author or credit)}</div>' if (author or credit) else ""}
        {f'<div class="cover-edition">{_e(edition)}</div>' if edition else ""}
      </div>

    </div>
  </div>
</div>"""


def _section_html(sec: Section, config: dict[str, Any]) -> str:
    lvl = min(sec.level, 3)
    heading = _e(sec.text)
    parts = [
        '<div class="section">',
        f'  <div class="section-{lvl}">{heading}</div>',
    ]
    if sec.synopsis and config.get("showSynopses", True):
        parts.append(f'  <div class="synopsis">{_e(sec.synopsis)}</div>')
    parts.append("</div>")
    return "\n".join(parts)


def _slug_html(slug: Slug, config: dict[str, Any]) -> str:
    sn = ""
    if slug.scene_number and config.get("sceneNumbers", True):
        sn = f'<span class="scene-number">{_e(str(slug.scene_number))}</span>'
    return f'<div class="scene-heading">{sn}{slug.text_html}</div>'


def _action_html(action: Action) -> str:
    cls = "action centered" if action.centered else "action"
    lines = "<br>".join(action.lines_html)
    return f'<div class="{cls}">{lines}</div>'


def _dialog_html(dialog: Dialog) -> str:
    parts = [
        '<div class="dialogue-block">',
        f'  <div class="character">{dialog.character_html}</div>',
    ]
    for is_paren, text_html in dialog.blocks:
        cls = "parenthetical" if is_paren else "dialogue"
        parts.append(f'  <div class="{cls}">{text_html}</div>')
    parts.append("</div>")
    return "\n".join(parts)


def _transition_html(trans: Transition) -> str:
    return f'<div class="transition">{trans.text_html}</div>'


# ---------------------------------------------------------------------------
# Main render
# ---------------------------------------------------------------------------


def render_html(elements: list, config: dict[str, Any]) -> str:
    css = build_css(config)
    show_title = config.get("titlePage", True)
    font = config.get("font", "Courier Prime")
    fb = config.get("fontFallback", "Courier")

    body: list[str] = []
    skip_next_pb = False  # suppress the PageBreak emitted by screenplain for "==="

    for element in elements:
        if isinstance(element, TitlePage):
            if show_title:
                body.append(_title_page_html(element, config))
            # The very next PageBreak (from the "===" line) must be swallowed —
            # the cover's own page-break-after: always already advances the page.
            skip_next_pb = True

        elif isinstance(element, PageBreak):
            if skip_next_pb:
                skip_next_pb = False
                continue
            body.append('<div class="page-break"></div>')
            skip_next_pb = False

        elif isinstance(element, Section):
            body.append(_section_html(element, config))
            skip_next_pb = False

        elif isinstance(element, Slug):
            body.append(_slug_html(element, config))
            skip_next_pb = False

        elif isinstance(element, Action):
            body.append(_action_html(element))
            skip_next_pb = False

        elif isinstance(element, Dialog):
            body.append(_dialog_html(element))
            skip_next_pb = False

        elif isinstance(element, Transition):
            body.append(_transition_html(element))
            skip_next_pb = False

    body_html = "\n".join(body)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Screenplay</title>
<style>
{css}
</style>
</head>
<body>
{body_html}
</body>
</html>"""
