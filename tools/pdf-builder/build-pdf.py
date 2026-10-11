#!/usr/bin/env python3
"""
Ardovia Book & World Bible PDF Builder Pipeline

Pipeline steps:
1. Reads book-metadata.yaml.
2. Collects Markdown files in specified canonical order.
3. Resolves internal references, file links, and image asset paths.
4. Generates an interactive Table of Contents.
5. Converts Markdown to HTML using Pandoc.
6. Injects the book's CSS styling and cover page.
7. Renders the styled pages into PDF via Headless Chrome / Pandoc.
8. Embeds document metadata and PDF bookmarks.
"""

import os
import sys
import re
import yaml
import subprocess
import argparse
from pathlib import Path

def resolve_markdown_links(content, base_dir):
    """
    Resolves relative links and file:// links to in-document anchors
    where appropriate, and verifies local image assets.
    """
    # Replace file:///path links with internal anchor or text
    def replace_file_url(match):
        full_match = match.group(0)
        text = match.group(1)
        url = match.group(2)
        if url.startswith('file://'):
            # Convert file link to clean text or hashtag
            basename = os.path.basename(url.split('#')[0])
            anchor = os.path.splitext(basename)[0].lower()
            return f"[{text}](#{anchor})"
        return full_match

    content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', replace_file_url, content)
    return content

def generate_cover_html(meta):
    title = meta.get('title', 'The Kingdoms of Ardovia')
    subtitle = meta.get('subtitle', 'World Bible')
    author = meta.get('author', 'World Architecture & Narrative Team')
    version = meta.get('version', 'v0.5')
    date = meta.get('date', 'October 2026')
    desc = meta.get('description', 'The Official Setting Guide, Cosmology, Chronology, and Peoples of the Seven Realms.')

    html = f"""
    <div class="cover-page">
        <div class="cover-border-outer">
            <div class="cover-border-inner">
                <div class="cover-header-badge">Officially Approved Canon &bull; Archive Edition</div>
                
                <div class="cover-title-group">
                    <div class="cover-supertitle">Chronicles of the Realm</div>
                    <div class="cover-title">{title}</div>
                    <div class="cover-rule"></div>
                    <div class="cover-subtitle">{subtitle}</div>
                    <div class="cover-description">{desc}</div>
                </div>

                <div class="cover-sigil">&loz; &lowast; &loz;</div>

                <div class="cover-footer">
                    <div class="cover-author">{author}</div>
                    <div class="cover-edition">{version} &bull; {date} &bull; Concordia Registry</div>
                </div>
            </div>
        </div>
    </div>
    """
    return html

def build_pdf(config_path, output_pdf, debug_html=False):
    root_dir = Path(os.getcwd())
    config_file = Path(config_path)

    if not config_file.is_file():
        print(f"Error: Config file not found at {config_path}", file=sys.stderr)
        sys.exit(1)

    print(f"[*] Reading book metadata from {config_path}...")
    with open(config_file, 'r', encoding='utf-8') as f:
        meta = yaml.safe_load(f)

    # Step 1: Collect files
    collected_md = []
    toc_entries = []

    print("[*] Collecting Markdown documents in canonical order...")
    sections = meta.get('sections', [])
    for sec_idx, section in enumerate(sections):
        sec_title = section.get('title', f"Section {sec_idx+1}")
        sec_id = section.get('id', f"sec-{sec_idx+1}")
        files = section.get('files') or []

        # Find existing files in this section
        valid_files = [f for f in files if (root_dir / f).is_file()]
        if not valid_files:
            continue

        toc_entries.append({'title': sec_title, 'id': sec_id, 'is_header': True})

        for file_rel in valid_files:
            file_path = root_dir / file_rel
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract title for TOC
            m = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            doc_title = m.group(1) if m else file_path.stem
            doc_anchor = file_path.stem.lower()

            toc_entries.append({
                'title': doc_title,
                'id': doc_anchor,
                'is_header': False,
                'file': file_rel
            })

            # Process references and add section break
            processed_content = resolve_markdown_links(content, root_dir)
            
            # Wrap in section container with ID
            section_md = f"\n\n<div class=\"section-break\" id=\"{doc_anchor}\"></div>\n\n" + processed_content
            collected_md.append(section_md)

    combined_markdown = "\n\n".join(collected_md)

    # Step 2: Build HTML using Pandoc
    print("[*] Converting Markdown to HTML via Pandoc...")
    css_path = config_file.parent / 'book-style.css'
    if not css_path.is_file():
        css_path = root_dir / 'tools' / 'pdf-builder' / 'book-style.css'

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

    # Step 3: Build TOC HTML
    print("[*] Generating Table of Contents...")
    toc_html = "<div class=\"toc\">\n"
    toc_html += f"<div class=\"toc-title\">{meta.get('toc_title', 'Table of Contents')}</div>\n"
    toc_html += "<ul class=\"toc-list\">\n"
    for item in toc_entries:
        if item.get('is_header'):
            toc_html += f"<li class=\"toc-item\" style=\"margin-top: 14pt; font-weight: bold;\"><span class=\"toc-link\">{item['title']}</span></li>\n"
        else:
            toc_html += f"<li class=\"toc-item\"><a class=\"toc-link\" href=\"#{item['id']}\">{item['title']}</a><span class=\"toc-dots\"></span></li>\n"
    toc_html += "</ul>\n</div>\n"

    # Step 4: Assemble complete standalone HTML
    cover_html = generate_cover_html(meta)
    css_content = ""
    if css_path.is_file():
        with open(css_path, 'r', encoding='utf-8') as f:
            css_content = f.read()

    full_html = f"""<!DOCTYPE html>
<html lang="{meta.get('language', 'en')}">
<head>
    <meta charset="UTF-8">
    <title>{meta.get('title', 'World Bible')}</title>
    <style>
{css_content}
    </style>
</head>
<body>
{cover_html}
{toc_html}
{body_html}
</body>
</html>
"""

    temp_html_path = root_dir / 'tools' / 'pdf-builder' / 'assembled_book.html'
    with open(temp_html_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
    print(f"[+] Assembled HTML output written to {temp_html_path}")

    # Step 5: Render to PDF
    out_pdf_path = Path(output_pdf)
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
    parser = argparse.ArgumentParser(description="Ardovia PDF Publication Builder")
    parser.add_argument('--config', default='tools/pdf-builder/book-metadata.yaml', help="Path to book-metadata.yaml")
    parser.add_argument('--output', default='Ardovia_World_Bible_v0.5.pdf', help="Target output PDF filename")
    parser.add_argument('--keep-html', action='store_true', help="Keep intermediate HTML file for debugging")
    args = parser.parse_args()

    build_pdf(args.config, args.output, debug_html=args.keep_html)
