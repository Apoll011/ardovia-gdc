"""
fountain2pdf/config.py
Configuration management for the Fountain-to-PDF renderer.
"""
from __future__ import annotations
import json
import os
from typing import Any

# ---------------------------------------------------------------------------
# Default configurations
# ---------------------------------------------------------------------------

_STYLE_CINEMATIC: dict[str, Any] = {
    "paper": "A4",
    "style": "cinematic",
    "font": "Courier Prime",
    "fontFallback": "Courier",
    "fontSize": 12,
    "sceneNumbers": True,
    "showSections": True,
    "showSynopses": True,
    "showNotes": False,
    "titlePage": True,
    "cover": {
        "headerBadge": "OFFICIALLY APPROVED CANON • SCREENPLAY EDITION",
        "supertitle": "CHRONICLES OF THE REALM",
        "subtitle": "CINEMATIC SCREENPLAY — OFFICIAL DRAMATIC CANON",
        "description": "The Feature Screenplay of the Seven Realms, Magic, and Destiny.",
        "registry": "CONCORDIA REGISTRY"
    },
    # Margins in mm
    "margins": {
        "top": 25,
        "bottom": 25,
        "left": 37,
        "right": 25
    },
    # Per-element vertical spacing (pt above / below each element)
    "spacing": {
        "action":           {"before": 0,  "after": 12},
        "sceneHeading":     {"before": 24, "after": 10},
        "character":        {"before": 18, "after": 0},
        "parenthetical":    {"before": 0,  "after": 0},
        "dialogue":         {"before": 0,  "after": 14},
        "transition":       {"before": 18, "after": 12},
        "pageBreak":        {"before": 0,  "after": 0},
        "section1":         {"before": 40, "after": 18},
        "section2":         {"before": 28, "after": 12},
        "section3":         {"before": 20, "after": 8},
        "synopsis":         {"before": 2,  "after": 20},
        "titlePage":        {"before": 0,  "after": 0}
    },
    # Font size overrides per element (em relative or pt absolute)
    "elementSizes": {
        "section1":         "1.35em",
        "section2":         "1.15em",
        "section3":         "1.05em",
        "synopsis":         "0.9em",
        "sceneHeading":     "1.0em",
        "character":        "1.0em",
        "dialogue":         "1.0em",
        "action":           "1.0em",
        "transition":       "1.0em"
    },
    # Colour palette (CSS colour values)
    "colours": {
        "section1":         "#1a1a2e",
        "section2":         "#16213e",
        "section3":         "#0f3460",
        "sectionDivider":   "#c8a96e",
        "synopsis":         "#5c5c7a",
        "synopsisBorder":   "#c8a96e",
        "sceneHeading":     "#000000",
        "action":           "#000000",
        "character":        "#000000",
        "dialogue":         "#000000",
        "transition":       "#000000",
        "pageNumber":       "#666666",
        "titleAccent":      "#c8a96e",
        "background":       "#ffffff"
    },
    # Section decorative options
    "sectionDivider":   True,   # horizontal rule under section 1
    "sectionNumbered":  False,  # whether to print section numbers
    # Dialogue layout (fractions of text-width)
    "dialogueLayout": {
        "characterIndent":   0.30,   # fraction from left
        "dialogueLeft":      0.17,
        "dialogueRight":     0.75,
        "parentheticalLeft": 0.22,
        "parentheticalRight": 0.70
    },
    "continuationText": "(CONT'D)",
    "moreText":         "(MORE)",
    "textSceneContinued": "CONTINUED",
    "splitDialogue": True,
    "eachSceneNewPage": False
}

_STYLE_TRADITIONAL: dict[str, Any] = {
    "paper": "A4",
    "style": "traditional",
    "font": "Courier Prime",
    "fontFallback": "Courier",
    "fontSize": 12,
    "sceneNumbers": True,
    "showSections": True,
    "showSynopses": True,
    "showNotes": False,
    "titlePage": True,
    "margins": {
        "top": 25,
        "bottom": 25,
        "left": 37,
        "right": 25
    },
    "spacing": {
        "action":           {"before": 0,  "after": 12},
        "sceneHeading":     {"before": 18, "after": 8},
        "character":        {"before": 12, "after": 0},
        "parenthetical":    {"before": 0,  "after": 0},
        "dialogue":         {"before": 0,  "after": 12},
        "transition":       {"before": 12, "after": 10},
        "pageBreak":        {"before": 0,  "after": 0},
        "section1":         {"before": 28, "after": 10},
        "section2":         {"before": 18, "after": 8},
        "section3":         {"before": 14, "after": 6},
        "synopsis":         {"before": 2,  "after": 14},
        "titlePage":        {"before": 0,  "after": 0}
    },
    "elementSizes": {
        "section1":         "1.1em",
        "section2":         "1.05em",
        "section3":         "1.0em",
        "synopsis":         "0.9em",
        "sceneHeading":     "1.0em",
        "character":        "1.0em",
        "dialogue":         "1.0em",
        "action":           "1.0em",
        "transition":       "1.0em"
    },
    "colours": {
        "section1":         "#000000",
        "section2":         "#000000",
        "section3":         "#000000",
        "sectionDivider":   "#000000",
        "synopsis":         "#444444",
        "synopsisBorder":   "#888888",
        "sceneHeading":     "#000000",
        "action":           "#000000",
        "character":        "#000000",
        "dialogue":         "#000000",
        "transition":       "#000000",
        "pageNumber":       "#666666",
        "titleAccent":      "#000000",
        "background":       "#ffffff"
    },
    "sectionDivider":   False,
    "sectionNumbered":  False,
    "dialogueLayout": {
        "characterIndent":   0.30,
        "dialogueLeft":      0.17,
        "dialogueRight":     0.75,
        "parentheticalLeft": 0.22,
        "parentheticalRight": 0.70
    },
    "continuationText": "(CONT'D)",
    "moreText":         "(MORE)",
    "textSceneContinued": "CONTINUED",
    "splitDialogue": True,
    "eachSceneNewPage": False
}

_DEFAULTS = {
    "cinematic": _STYLE_CINEMATIC,
    "traditional": _STYLE_TRADITIONAL,
}


def _deep_merge(base: dict, override: dict) -> dict:
    """Recursively merge override into base, returning a new dict."""
    result = dict(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(result.get(k), dict):
            result[k] = _deep_merge(result[k], v)
        else:
            result[k] = v
    return result


def load_config(config_path: str | None = None, style_override: str | None = None) -> dict[str, Any]:
    """
    Load and merge configuration.

    Priority (highest to lowest):
      1. CLI flags (style_override, paper, etc. — applied by caller)
      2. User config file (config_path)
      3. Style defaults (cinematic / traditional)
    """
    # Start from style default
    user_style = "cinematic"  # sensible default

    user_config: dict[str, Any] = {}
    if config_path and os.path.isfile(config_path):
        with open(config_path, encoding="utf-8") as fh:
            raw = json.load(fh)
        # Support both flat and nested configs (e.g. the old afterwriting format)
        if "options" in raw:
            raw = raw["options"]
        user_config = raw
        if "style" in user_config:
            user_style = user_config["style"]

    # Allow CLI to force a style
    if style_override:
        user_style = style_override.lower()

    base = _DEFAULTS.get(user_style, _STYLE_CINEMATIC)
    merged = _deep_merge(base, user_config)

    if style_override:
        merged["style"] = style_override.lower()

    return merged
