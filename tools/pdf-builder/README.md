# Ardovia PDF Publication Pipeline

This directory contains the automated pipeline for generating published PDFs of **The Kingdoms of Ardovia** World Bible and Game Design Documents.

---

## What the Build Process Does:
1. **Reads Book Metadata:** Parses `book-metadata.yaml` for titles, subtitles, versioning, author info, and file manifest.
2. **Collects Markdown in Order:** Gathers chapters and sections sequentially.
3. **Resolves Internal References:** Rewrites internal links, file anchors, and validates assets.
4. **Processes Images & Assets:** Embeds and links image references.
5. **Generates Table of Contents:** Creates an interactive styled TOC linking to every document.
6. **Converts Markdown to HTML:** Runs Pandoc with GitHub-flavored markdown, raw HTML, tables, and code block extensions.
7. **Applies CSS Book Styles:** Injects `book-style.css` (Cinzel/Lora classical typography, formal headers, borders, callouts, and clean tables).
8. **Renders to PDF:** Compiles pages into PDF with page numbering and running headers.
9. **Adds Bookmarks & Metadata:** Configures document title, author, and interactive navigational bookmarks.

The print canvas uses zero page margins and applies the interior reading margins
to the document body. Cover and part-divider artwork explicitly bleeds through
those body margins, keeping full-page designs flush with the physical A4 page.
Tables repeat their header row when they continue across pages, so long
reference tables remain readable.

---

## How to Run in the Terminal:

### 1. Primary Engine (Pandoc + Modern HTML5/Chrome Engine — Recommended)
```bash
./tools/pdf-builder/build-pdf.py --output Ardovia_World_Bible_v0.5.pdf
```

To preserve the intermediate assembled HTML for inspection:
```bash
./tools/pdf-builder/build-pdf.py --output output.pdf --keep-html
```

If the cover appears reduced or leaves a white strip around the artwork, rebuild
with the primary engine rather than printing the intermediate HTML from a
browser window. The builder supplies the A4 page geometry and print settings
itself.

### 2. Alternative Engine (Pandoc + LaTeX / XeLaTeX)
If `xelatex` or `pdflatex` is installed on your Linux environment:
```bash
./tools/pdf-builder/build-pdf-latex.py --output Ardovia_World_Bible_LaTeX.pdf
```
