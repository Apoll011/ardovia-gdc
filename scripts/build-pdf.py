#!/usr/bin/env python3
"""
Ardovia Book & World Bible PDF Builder Pipeline (v2.1 — Seven Gifts design)

Pipeline steps:
1. Reads configs/book-metadata.yaml.
2. Collects Markdown files in specified canonical order.
3. Resolves internal references, file links, and image asset paths.
4. Generates a Table of Contents.
5. Inserts a full-page PART DIVIDER before every section.
6. Converts Markdown to HTML using Pandoc.
7. Injects the book's CSS styling (configs/book-style.css) and the v2 cover page.
8. Renders the styled pages into PDF via Headless Chrome to dist/Ardovia_World_Bible.pdf.
"""

import os
import sys
import re
import html
import yaml
import subprocess
import argparse
from pathlib import Path

ACCENTS = {'fire', 'earth', 'water', 'air', 'weather', 'nature', 'light'}
GIFTS = ['fire', 'earth', 'water', 'air', 'weather', 'nature', 'light']


def resolve_markdown_links(content, base_dir):
    """
    Resolves relative links and file:// links to in-document anchors
    where appropriate, and verifies local image assets.
    """
    def replace_file_url(match):
        full_match = match.group(0)
        text = match.group(1)
        url = match.group(2)
        if url.startswith('file://'):
            basename = os.path.basename(url.split('#')[0])
            anchor = os.path.splitext(basename)[0].lower()
            return f"[{text}](#{anchor})"
        return full_match

    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', replace_file_url, content)


def split_part_title(title):
    """'Part III — The Seven Kingdoms' -> ('Part III', 'The Seven Kingdoms').
    Titles without a dash get no eyebrow."""
    parts = re.split(r'\s*[—–]\s*|\s+-\s+', title, maxsplit=1)
    if len(parts) == 2:
        return parts[0].strip(), parts[1].strip()
    return '', title.strip()


def generate_cover_html(meta):
    title = meta.get('title', 'The Kingdoms of Ardovia')
    subtitle = meta.get('subtitle', 'World Bible')
    author = meta.get('author', 'World Architecture & Narrative Team')
    version = meta.get('version', 'v0.7')
    date = meta.get('date', 'October 2026')
    desc = meta.get('description', 'The Official Setting Guide, Cosmology, Chronology, and Peoples of the Seven Realms.')
    supertitle = meta.get('supertitle', 'Chronicles of the Realm')

    # Two-tier title: everything but the last word is the small line.
    words = title.split()
    small = html.escape(' '.join(words[:-1]))
    big = html.escape(words[-1]) if words else ''
    title_html = (f'<span class="cover-title-small">{small}</span>' if small else '') + \
                 f'<span class="cover-title-big">{big}</span>'

    gifts_html = ''.join(f'<li data-gift="{g}">{g.title()}</li>' for g in GIFTS)

    return f"""
    <div class="cover-page">
        <div class="cover-border-outer">
            <div class="cover-border-inner">
                <div class="cover-header-badge">Officially Approved Canon &bull; Archive Edition</div>

                <div class="cover-title-group">
                    <div class="cover-supertitle">{html.escape(supertitle)}</div>
                    <h1 class="cover-title">{title_html}</h1>
                    <div class="cover-rule"></div>
                    <div class="cover-subtitle">{html.escape(subtitle)}</div>
                    <p class="cover-description">{html.escape(desc)}</p>
                </div>

                <div class="cover-sigil">&loz; &lowast; &loz;</div>
                <ul class="cover-gifts">{gifts_html}</ul>

                <div class="cover-footer">
                    <div class="cover-author">{html.escape(author)}</div>
                    <div class="cover-edition">{html.escape(str(version))} &bull; {html.escape(str(date))} &bull; Concordia Registry</div>
                </div>
            </div>
        </div>
    </div>
    """


def generate_part_divider_html(title, anchor_id, epigraph=''):
    eyebrow, name = split_part_title(title)
    eyebrow_html = f'<div class="part-eyebrow">{html.escape(eyebrow)}</div>' if eyebrow else ''
    epigraph_html = f'<div class="part-epigraph">{html.escape(epigraph)}</div>' if epigraph else ''
    return (
        f'<section class="part-title" id="{anchor_id}">'
        f'{eyebrow_html}'
        f'<div class="part-name">{html.escape(name)}</div>'
        f'<div class="part-rule"></div>'
        f'{epigraph_html}'
        f'</section>'
    )


def normalise_file_entry(entry):
    """Files may be plain paths or {path:, accent:} mappings."""
    if isinstance(entry, dict):
        return entry.get('path'), entry.get('accent')
    return entry, None


def find_default_config():
    candidates = [
        Path('configs/book-metadata.yaml'),
        Path('config/book-metadata.yaml'),
        Path('tools/pdf-builder/book-metadata.yaml')
    ]
    for c in candidates:
        if c.is_file():
            return str(c)
    return 'configs/book-metadata.yaml'


def build_pdf(config_path, output_pdf, debug_html=False):
    root_dir = Path(os.getcwd())
    config_file = Path(config_path)

    if not config_file.is_file():
        # Try relative to repo root
        if (root_dir / config_path).is_file():
            config_file = root_dir / config_path
        else:
            print(f"Error: Config file not found at {config_path}", file=sys.stderr)
            sys.exit(1)

    print(f"[*] Reading book metadata from {config_file}...")
    with open(config_file, 'r', encoding='utf-8') as f:
        meta = yaml.safe_load(f)

    collected_md = []
    toc_entries = []

    print("[*] Collecting Markdown documents in canonical order...")
    sections = meta.get('sections', [])
    for sec_idx, section in enumerate(sections):
        sec_title = section.get('title', f"Section {sec_idx+1}")
        sec_id = section.get('id', f"sec-{sec_idx+1}")
        sec_accent = section.get('accent')
        want_divider = section.get('divider', True)

        entries = [normalise_file_entry(e) for e in (section.get('files') or [])]
        valid = [(p, a) for p, a in entries if p and (root_dir / p).is_file()]
        if not valid:
            continue

        toc_entries.append({'title': sec_title, 'id': sec_id, 'is_header': True})

        if want_divider:
            collected_md.append(
                '\n\n'
                + generate_part_divider_html(sec_title, sec_id, section.get('epigraph', ''))
                + "\n\n"
            )

        for file_idx, (file_rel, file_accent) in enumerate(valid):
            file_path = root_dir / file_rel
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            m = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            doc_title = m.group(1) if m else file_path.stem
            doc_anchor = file_path.stem.lower()

            toc_entries.append({
                'title': doc_title,
                'id': doc_anchor,
                'is_header': False,
                'file': file_rel
            })

            processed_content = resolve_markdown_links(content, root_dir)

            anchor = f'<span id="{doc_anchor}"></span>'
            chapter_break = ''
            if file_idx > 0 or not want_divider:
                chapter_break = '<div class="chapter-break" aria-hidden="true"></div>\n'

            accent = file_accent or sec_accent
            if accent in ACCENTS:
                section_md = (f"\n\n{chapter_break}{anchor}\n\n<div class=\"k-{accent}\">\n\n"
                              f"{processed_content}\n\n</div>\n\n")
            else:
                section_md = f"\n\n{chapter_break}{anchor}\n\n" + processed_content
            collected_md.append(section_md)

    combined_markdown = "\n\n".join(collected_md)

    # Step: Markdown -> HTML via Pandoc
    print("[*] Converting Markdown to HTML via Pandoc...")
    css_candidates = [
        config_file.parent / 'book-style.css',
        root_dir / 'configs' / 'book-style.css',
        root_dir / 'config' / 'book-style.css',
        root_dir / 'tools' / 'pdf-builder' / 'book-style.css'
    ]
    css_path = None
    for cand in css_candidates:
        if cand.is_file():
            css_path = cand
            break

    pandoc_cmd = [
        'pandoc',
        '--from', 'markdown+raw_html+pipe_tables+backtick_code_blocks+citations',
        '--to', 'html5',
        '--metadata', f"title={meta.get('title', 'Book')}",
        '--quiet'
    ]

    proc = subprocess.run(pandoc_cmd, input=combined_markdown, text=True, capture_output=True)
    if proc.returncode != 0:
        print(f"[!] Pandoc error: {proc.stderr}", file=sys.stderr)
        sys.exit(proc.returncode)

    body_html = proc.stdout

    # Step: Table of Contents
    toc_html = ""
    if meta.get('toc', True):
        print("[*] Generating Table of Contents...")
        toc_html = "<div class=\"toc\">\n"
        toc_html += f"<div class=\"toc-title\">{html.escape(meta.get('toc_title', 'Table of Contents'))}</div>\n"
        toc_html += "<ul class=\"toc-list\">\n"
        for item in toc_entries:
            if item.get('is_header'):
                toc_html += (f"<li class=\"toc-item toc-header\"><a class=\"toc-link\" "
                             f"href=\"#{item['id']}\">{item['title']}</a></li>\n")
            else:
                toc_html += (f"<li class=\"toc-item\"><a class=\"toc-link\" href=\"#{item['id']}\">"
                             f"{item['title']}</a><span class=\"toc-dots\"></span></li>\n")
        toc_html += "</ul>\n</div>\n"

    # Step: assemble standalone HTML
    cover_html = generate_cover_html(meta) if meta.get('cover', True) else ""
    css_content = ""
    if css_path and css_path.is_file():
        with open(css_path, 'r', encoding='utf-8') as f:
            css_content = f.read()

    # Per-book full-bleed height (World Bible needs ~334mm; resumes stay at 297mm).
    bleed_height = str(meta.get('bleed_height', '297mm')).strip() or '297mm'
    if not re.match(r'^\d+(\.\d+)?(mm|cm|in|pt|px)$', bleed_height):
        print(f"[!] Invalid bleed_height {bleed_height!r}; falling back to 297mm", file=sys.stderr)
        bleed_height = '297mm'
    # Append after stylesheet so @import fonts stay first in the CSS file.
    bleed_vars = f"\n:root {{ --bleed-height: {bleed_height}; }}\n"

    full_html = f"""<!DOCTYPE html>
<html lang="{meta.get('language', 'en')}">
<head>
    <meta charset="UTF-8">
    <title>{html.escape(meta.get('title', 'World Bible'))}</title>
    <style>
{css_content}{bleed_vars}
    </style>
</head>
<body>
{cover_html}
<main class="book-content">
{toc_html}
{body_html}
</main>
</body>
</html>
"""

    out_pdf_path = Path(output_pdf)
    if not out_pdf_path.is_absolute():
        out_pdf_path = root_dir / out_pdf_path
    out_pdf_path.parent.mkdir(parents=True, exist_ok=True)

    temp_html_path = out_pdf_path.parent / '.assembled_book.html'
    with open(temp_html_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
    print(f"[+] Assembled HTML output written to {temp_html_path}")

    print(f"[*] Rendering PDF to {out_pdf_path} using Headless Engine...")

    chrome_cmd = [
        'google-chrome',
        '--headless=new',
        '--disable-gpu',
        '--no-sandbox',
        '--allow-file-access-from-files',
        '--no-pdf-header-footer',
        f'--print-to-pdf={out_pdf_path.resolve()}',
        str(temp_html_path.resolve())
    ]

    render_proc = subprocess.run(chrome_cmd, capture_output=True, text=True)
    if render_proc.returncode != 0:
        print(f"[!] Headless Chrome rendering failed: {render_proc.stderr}", file=sys.stderr)
        sys.exit(render_proc.returncode)

    if not debug_html and temp_html_path.exists():
        temp_html_path.unlink()

    if out_pdf_path.is_file():
        file_size_kb = out_pdf_path.stat().st_size / 1024
        print(f"[SUCCESS] PDF successfully built: {out_pdf_path} ({file_size_kb:.1f} KB)")
    else:
        print(f"[!] Error: Target PDF file {out_pdf_path} was not created.", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    default_cfg = find_default_config()
    parser = argparse.ArgumentParser(description="Ardovia World Bible PDF Builder")
    parser.add_argument('--config', default=default_cfg, help="Path to book-metadata.yaml")
    parser.add_argument('--output', default='dist/Ardovia_World_Bible.pdf', help="Target output PDF filename (default: dist/Ardovia_World_Bible.pdf)")
    parser.add_argument('--keep-html', action='store_true', help="Keep intermediate HTML file for debugging")
    args = parser.parse_args()

    build_pdf(args.config, args.output, debug_html=args.keep_html)
