#!/usr/bin/env python3
"""
Ardovia Pandoc + LaTeX PDF Builder (Alternative Engine)

Usage:
    ./scripts/build-pdf-latex.py --output dist/Ardovia_World_Bible_LaTeX.pdf
Requires pdflatex or xelatex installed on the system.
"""

import os
import sys
import yaml
import subprocess
import argparse
from pathlib import Path

def build_latex_pdf(config_path, output_pdf):
    root_dir = Path(os.getcwd())
    config_file = Path(config_path)

    if not config_file.is_file():
        if (root_dir / config_path).is_file():
            config_file = root_dir / config_path
        else:
            print(f"Error: Config file not found at {config_path}", file=sys.stderr)
            sys.exit(1)

    with open(config_file, 'r', encoding='utf-8') as f:
        meta = yaml.safe_load(f)

    # Collect markdown files
    collected_files = []
    sections = meta.get('sections', [])
    for section in sections:
        for file_rel in section.get('files', []):
            file_path = root_dir / file_rel
            if file_path.is_file():
                collected_files.append(str(file_path))

    if not collected_files:
        print("Error: No files found to build.", file=sys.stderr)
        sys.exit(1)

    print(f"[*] Building LaTeX PDF with {len(collected_files)} files...")
    
    out_pdf_path = Path(output_pdf)
    if not out_pdf_path.is_absolute():
        out_pdf_path = root_dir / out_pdf_path
    out_pdf_path.parent.mkdir(parents=True, exist_ok=True)

    pandoc_cmd = [
        'pandoc',
        *collected_files,
        '-o', str(out_pdf_path),
        '--toc',
        '--toc-depth=2',
        '--number-sections',
        '-V', f"title={meta.get('title', 'Ardovia World Bible')}",
        '-V', f"subtitle={meta.get('subtitle', '')}",
        '-V', f"author={meta.get('author', 'Ardovia Team')}",
        '-V', f"date={meta.get('date', '2026')}",
        '-V', 'geometry:margin=1in',
        '-V', 'documentclass=report',
        '--pdf-engine=xelatex'
    ]

    res = subprocess.run(pandoc_cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[!] LaTeX build failed: {res.stderr}", file=sys.stderr)
        print("[*] Note: If xelatex/pdflatex is not installed on this system, use the primary HTML/Chrome pipeline: ./scripts/build-pdf.py")
        sys.exit(res.returncode)

    print(f"[SUCCESS] LaTeX PDF generated: {out_pdf_path}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Pandoc + LaTeX Builder")
    parser.add_argument('--config', default='configs/book-metadata.yaml')
    parser.add_argument('--output', default='dist/Ardovia_World_Bible_LaTeX.pdf')
    args = parser.parse_args()
    build_latex_pdf(args.config, args.output)
