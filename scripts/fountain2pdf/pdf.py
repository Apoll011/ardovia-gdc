"""
fountain2pdf/pdf.py
PDF generation using WeasyPrint.
"""
from __future__ import annotations

import os
from typing import Any

import weasyprint


import shutil
import subprocess
import tempfile
import sys


def _find_chrome() -> str | None:
    for cmd in ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser"]:
        path = shutil.which(cmd)
        if path:
            return path
    return None


def _find_pdf_merger() -> tuple[str | None, str | None]:
    if shutil.which("pdfunite"):
        return ("pdfunite", shutil.which("pdfunite"))
    if shutil.which("gs"):
        return ("gs", shutil.which("gs"))
    return (None, None)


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
    from .renderer import render_html, render_cover_html, render_body_html
    from .parser import TitlePage, PageBreak

    show_title = config.get("titlePage", True)
    tp_element: TitlePage | None = None
    body_elements: list = []

    if show_title:
        skip_first_pb = False
        for elem in elements:
            if isinstance(elem, TitlePage) and tp_element is None:
                tp_element = elem
                skip_first_pb = True
            elif skip_first_pb and isinstance(elem, PageBreak):
                skip_first_pb = False
                continue
            else:
                body_elements.append(elem)
    else:
        body_elements = list(elements)

    chrome_bin = _find_chrome()
    merger_type, merger_bin = _find_pdf_merger()

    if tp_element is not None and chrome_bin and merger_bin:
        try:
            with tempfile.TemporaryDirectory() as tmpdir:
                cover_html_path = os.path.join(tmpdir, "cover.html")
                cover_pdf_path = os.path.join(tmpdir, "cover.pdf")
                body_pdf_path = os.path.join(tmpdir, "body.pdf")

                cover_html = render_cover_html(tp_element, config)
                with open(cover_html_path, "w", encoding="utf-8") as f:
                    f.write(cover_html)

                chrome_cmd = [
                    chrome_bin,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--allow-file-access-from-files",
                    "--no-pdf-header-footer",
                    f"--print-to-pdf={cover_pdf_path}",
                    cover_html_path,
                ]
                res = subprocess.run(chrome_cmd, capture_output=True, text=True)
                if res.returncode == 0 and os.path.isfile(cover_pdf_path):
                    body_html = render_body_html(body_elements, config)
                    html_to_pdf(body_html, body_pdf_path, config)

                    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
                    if merger_type == "pdfunite":
                        m_cmd = [merger_bin, cover_pdf_path, body_pdf_path, output_path]
                    else:
                        m_cmd = [
                            merger_bin,
                            "-q",
                            "-dNOPAUSE",
                            "-dBATCH",
                            "-sDEVICE=pdfwrite",
                            f"-sOutputFile={output_path}",
                            cover_pdf_path,
                            body_pdf_path,
                        ]
                    m_res = subprocess.run(m_cmd, capture_output=True, text=True)
                    if m_res.returncode == 0 and os.path.isfile(output_path):
                        return
                    else:
                        print(f"[Warning] PDF merge failed ({m_res.stderr}); falling back to WeasyPrint.", file=sys.stderr)
                else:
                    print(f"[Warning] Chrome cover rendering failed ({res.stderr}); falling back to WeasyPrint.", file=sys.stderr)
        except Exception as exc:
            print(f"[Warning] Composite PDF generation failed ({exc}); falling back to WeasyPrint.", file=sys.stderr)

    # Fallback: render complete document with WeasyPrint
    html_str = render_html(elements, config)
    html_to_pdf(html_str, output_path, config)

