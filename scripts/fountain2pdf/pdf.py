"""
fountain2pdf/pdf.py
PDF generation using WeasyPrint.
"""
from __future__ import annotations

import os
from typing import Any

import weasyprint


def html_to_pdf(html_str: str, output_path: str, config: dict[str, Any]) -> None:
    """
    Render an HTML string to a PDF file using WeasyPrint.

    WeasyPrint is chosen because:
    - Full CSS Paged Media support (page size, margins, @page rules)
    - Counter-based page numbers via CSS
    - Excellent font embedding
    - Native Linux operation with no browser dependency
    - Handles page-break-inside, page-break-before, page-break-after
    """
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    doc = weasyprint.HTML(string=html_str)
    doc.write_pdf(output_path)


def generate_pdf(elements: list, output_path: str, config: dict[str, Any]) -> None:
    """Full pipeline: elements → HTML → PDF."""
    from .renderer import render_html
    html_str = render_html(elements, config)
    html_to_pdf(html_str, output_path, config)
