# Screenplay CLI — Documentation

A professional Fountain-to-PDF compiler for *The Kingdoms of Ardóvia*.
Built on [screenplain](https://github.com/vilcans/screenplain) + [WeasyPrint](https://weasyprint.org/).
**Does not use Afterwriting.**

---

## Installation

### Requirements

- Ubuntu Linux (tested on Ubuntu 22.04+)
- Python 3.10+
- pip3

### One-time setup

```bash
# From the Ardovia project root:
pip3 install screenplain weasyprint --break-system-packages
```

That's it. No Node.js dependencies. No Afterwriting.

---

## Usage

```bash
# Default build (uses configs/screenplay.json)
bash screenplay.sh

# Or use the CLI directly:
python3 scripts/screenplay build screenplay/The_Kingdoms_Of_Ardovia_v1.fountain.md

# Specify output path
python3 scripts/screenplay build opening.fountain.md --output dist/opening.pdf

# Choose paper size
python3 scripts/screenplay build opening.fountain.md --paper a4

# Choose style
python3 scripts/screenplay build opening.fountain.md --style cinematic
python3 scripts/screenplay build opening.fountain.md --style traditional

# Watch mode (auto-rebuild on save)
python3 scripts/screenplay watch opening.fountain.md

# Help
python3 scripts/screenplay --help
```

---

## Supported Fountain Syntax

### Title Page

```fountain
Title: _**THE KINGDOMS OF ARDOVIA**_
Credit: Written by Tiago Inês
Author: Tiago Inês
Format: Fountain Screenplay
Draft date: October 2026
Version: 1.1

===
```

### Sections (all 3 levels)

```fountain
# PART 1 — OPENING CINEMATIC
## SEQ. A — BEFORE THE WORLD
### SEQUENCE GROUP — THE CREATION
```

### Synopses

```fountain
= The creation of Ardovia, the seven Gifts of magic, and the fateful night Grannus discovers the Shadow invasion.
```

Synopses render beneath their parent section in italic, muted text with a left accent bar.

### Scene Headings

```fountain
EXT. THE VOID - BEFORE TIME
INT. AETHELON - GRANNUS'S STUDY - NIGHT
```

Force a scene heading with a leading `.` when the parser might misidentify it:

```fountain
.EXT. THE VOID - CONTINUOUS
```

### Action

```fountain
BLACK.

Silence for three seconds.

The tone holds.
```

Each paragraph is a separate action block. No extra blank lines needed in the source to increase spacing — that's controlled by config.

### Dialogue

```fountain
OLD MAN (V.O.)
(warm, unhurried, intimate)
Before the first kingdom.
Before the first king.
```

### Transitions

```fountain
> FADE IN:
CUT TO:
> FADE TO BLACK.
```

### Page Breaks

```fountain
===
```

### Inline Notes (stripped from output)

```fountain
[[VISUAL NOTE: The primordial darkness is a warm black and deep umber tone.]]
```

Notes are stripped by default (`showNotes: false`). Set `showNotes: true` to render them as action blocks.

---

## Configuration Reference

`configs/screenplay.json` controls all rendering behaviour.

```json
{
  "paper": "A4",              // "A4" or "Letter"
  "style": "cinematic",       // "cinematic" or "traditional"
  "font": "Courier Prime",    // bundled in scripts/fonts/
  "fontSize": 12,             // base font size in pt
  "sceneNumbers": true,       // show scene numbers
  "showSections": true,       // render # section headings
  "showSynopses": true,       // render = synopsis lines
  "showNotes": false,         // render [[inline notes]]
  "titlePage": true,          // render title page

  "margins": {
    "top": 25,    "bottom": 25,
    "left": 37,   "right": 25   // mm
  },

  "spacing": {
    "action":       { "before": 0,  "after": 12 },
    "sceneHeading": { "before": 24, "after": 10 },
    "character":    { "before": 18, "after": 0  },
    "dialogue":     { "before": 0,  "after": 14 },
    "transition":   { "before": 18, "after": 12 },
    "section1":     { "before": 40, "after": 18 },
    "section2":     { "before": 28, "after": 12 },
    "section3":     { "before": 20, "after": 8  },
    "synopsis":     { "before": 2,  "after": 20 }
  },

  "colours": {
    "section1":       "#1a1a2e",   // dark navy — PART headings
    "section2":       "#16213e",   // SEQ. headings
    "section3":       "#0f3460",   // sub-sequence headings
    "sectionDivider": "#c8a96e",   // gold rule under PART headings
    "synopsis":       "#5c5c7a",   // italic synopsis text
    "synopsisBorder": "#c8a96e",   // gold left bar on synopsis
    "titleAccent":    "#c8a96e"    // gold title underline
  },

  "sectionDivider": true   // gold rule below Level 1 headings
}
```

All `spacing` values are in points (pt). `before` = margin-top, `after` = margin-bottom.

---

## Styles

### Cinematic (default)

Designed for video-game cinematic production:

- Dark navy section headings with gold accent dividers
- Gold left-bar on synopses with muted purple text
- Generous vertical spacing for readability
- Courier Prime embedded

### Traditional

Classic screenplay layout:

- Black headings, minimal decoration
- No gold accents
- Compact spacing closer to industry-standard screenplay format

Switch with `--style traditional` or set `"style": "traditional"` in the config.

---

## Architecture

```
.fountain.md file
      │
      ▼
  screenplain parser
  (handles title page, sections, synopses,
   sluglines, action, dialogue, transitions)
      │
      ▼
  Structured element list
  (TitlePage, Section, Slug, Action, Dialog, Transition, PageBreak)
      │
      ▼
  HTML renderer
  (configurable CSS, dialogue indentation,
   section hierarchy, page-break rules)
      │
      ▼
  WeasyPrint (CSS Paged Media)
  (font embedding, page numbers, A4/Letter)
      │
      ▼
  Professional PDF
```

**Key files:**

| File | Purpose |
|------|---------|
| `scripts/screenplay` | CLI entry point |
| `scripts/fountain2pdf/config.py` | Config loading & defaults |
| `scripts/fountain2pdf/parser.py` | Fountain parsing via screenplain |
| `scripts/fountain2pdf/richtext.py` | RichString → HTML conversion |
| `scripts/fountain2pdf/renderer.py` | HTML & CSS generation |
| `scripts/fountain2pdf/pdf.py` | WeasyPrint PDF rendering |
| `scripts/fonts/` | Bundled Courier Prime TTF files |
| `configs/screenplay.json` | Project configuration |
| `screenplay.sh` | Convenience build wrapper |

---

## Output Files

| File | Description |
|------|-------------|
| `dist/The_Kingdoms_of_Ardovia_Screenplay.pdf` | Main cinematic build |
| `dist/The_Kingdoms_of_Ardovia_Traditional.pdf` | Traditional style build |
| `dist/sample.pdf` | Sample screenplay demonstration |

---

## Troubleshooting

**`ModuleNotFoundError: No module named 'screenplain'`**
```bash
pip3 install screenplain --break-system-packages
```

**`ModuleNotFoundError: No module named 'weasyprint'`**
```bash
pip3 install weasyprint --break-system-packages
```

**Font renders as system Courier instead of Courier Prime**

Check that the TTF files exist in `scripts/fonts/`:
```bash
ls scripts/fonts/
# Should show: CourierPrime-Regular.ttf, CourierPrime-Bold.ttf, etc.
```

**PDF has no page numbers**

WeasyPrint uses CSS `@page` with `counter(page)`. This requires WeasyPrint ≥ 55. Check version:
```bash
python3 -c "import weasyprint; print(weasyprint.__version__)"
```
