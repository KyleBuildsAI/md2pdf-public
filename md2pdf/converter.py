"""Core Markdown-to-PDF conversion engine."""

from pathlib import Path
from typing import Optional

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name, guess_lexer, TextLexer
from weasyprint import HTML

from .themes import get_theme_css, THEMES
from .toc import extract_toc_html


MARKDOWN_EXTENSIONS = [
    "tables",
    "fenced_code",
    "toc",
    "codehilite",
    "meta",
    "attr_list",
    "def_list",
    "footnotes",
    "md_in_html",
]

MARKDOWN_EXTENSION_CONFIGS = {
    "codehilite": {
        "css_class": "highlight",
        "guess_lang": True,
        "linenums": False,
    },
    "toc": {
        "permalink": False,
    },
}


def _build_html_document(
    body: str,
    css: str,
    highlight_css: str,
    title: str = "Document",
) -> str:
    """Wrap converted HTML body in a full HTML document with styles."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{title}</title>
    <style>
{css}

/* Syntax highlighting */
{highlight_css}
    </style>
</head>
<body>
{body}
</body>
</html>"""


def render_markdown_to_html(source: str) -> str:
    """Convert raw Markdown text to an HTML fragment."""
    md = markdown.Markdown(
        extensions=MARKDOWN_EXTENSIONS,
        extension_configs=MARKDOWN_EXTENSION_CONFIGS,
    )
    return md.convert(source)


def convert(
    source: str,
    output_path: Optional[str] = None,
    theme: str = "modern",
    include_toc: bool = False,
    highlight_style: str = "monokai",
    title: str = "Document",
) -> bytes:
    """Convert a Markdown string to PDF bytes.

    Args:
        source: Raw Markdown text.
        output_path: If provided, write the PDF to this file path.
        theme: Name of a built-in theme or path to a custom CSS file.
        include_toc: Whether to prepend a table of contents.
        highlight_style: Pygments style name for code highlighting.
        title: HTML document title.

    Returns:
        The generated PDF as bytes.
    """
    body_html = render_markdown_to_html(source)

    if include_toc:
        toc_html = extract_toc_html(source)
        body_html = toc_html + "\n" + body_html

    theme_css = get_theme_css(theme)
    highlight_css = HtmlFormatter(style=highlight_style).get_style_defs(".highlight")

    full_html = _build_html_document(
        body=body_html,
        css=theme_css,
        highlight_css=highlight_css,
        title=title,
    )

    pdf_bytes = HTML(string=full_html).write_pdf()

    if output_path:
        out = Path(output_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(pdf_bytes)

    return pdf_bytes


def convert_file(
    input_path: str,
    output_path: Optional[str] = None,
    theme: str = "modern",
    include_toc: bool = False,
    highlight_style: str = "monokai",
) -> bytes:
    """Convert a Markdown file to PDF.

    Args:
        input_path: Path to the Markdown file.
        output_path: Destination PDF path. Defaults to the input name with .pdf.
        theme: Built-in theme name or path to custom CSS.
        include_toc: Prepend a table of contents.
        highlight_style: Pygments style for code blocks.

    Returns:
        The generated PDF as bytes.
    """
    src = Path(input_path)
    if not src.exists():
        raise FileNotFoundError(f"Markdown file not found: {input_path}")

    source = src.read_text(encoding="utf-8")
    title = src.stem.replace("_", " ").replace("-", " ").title()

    if output_path is None:
        output_path = str(src.with_suffix(".pdf"))

    return convert(
        source=source,
        output_path=output_path,
        theme=theme,
        include_toc=include_toc,
        highlight_style=highlight_style,
        title=title,
    )
