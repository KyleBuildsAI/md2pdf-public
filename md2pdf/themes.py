"""Built-in CSS themes and custom theme loader."""

from pathlib import Path
from typing import Dict


ACADEMIC = """
/* Academic -- serif fonts, generous margins, print-friendly */
@page {
    size: A4;
    margin: 2.5cm 3cm;
    @bottom-center {
        content: counter(page);
        font-size: 9pt;
        color: #666;
    }
}

body {
    font-family: "Georgia", "Times New Roman", serif;
    font-size: 12pt;
    line-height: 1.8;
    color: #1a1a1a;
}

h1, h2, h3, h4, h5, h6 {
    font-family: "Georgia", serif;
    color: #2c3e50;
    margin-top: 1.4em;
    margin-bottom: 0.6em;
    page-break-after: avoid;
}

h1 { font-size: 24pt; border-bottom: 2px solid #2c3e50; padding-bottom: 0.3em; }
h2 { font-size: 18pt; border-bottom: 1px solid #bdc3c7; padding-bottom: 0.2em; }
h3 { font-size: 14pt; }

p { margin: 0.8em 0; text-align: justify; }
blockquote {
    border-left: 4px solid #7f8c8d;
    margin: 1em 0;
    padding: 0.5em 1em;
    color: #555;
    font-style: italic;
}

code {
    font-family: "Courier New", monospace;
    font-size: 10pt;
    background: #f5f5f5;
    padding: 0.15em 0.3em;
    border-radius: 3px;
}

pre {
    background: #f8f8f8;
    border: 1px solid #ddd;
    border-radius: 4px;
    padding: 1em;
    overflow-x: auto;
    page-break-inside: avoid;
}

pre code { background: none; padding: 0; }

table {
    border-collapse: collapse;
    width: 100%;
    margin: 1em 0;
    page-break-inside: avoid;
}

th, td {
    border: 1px solid #aaa;
    padding: 0.5em 0.75em;
    text-align: left;
}

th { background: #ecf0f1; font-weight: bold; }
tr:nth-child(even) { background: #fafafa; }

a { color: #2980b9; text-decoration: none; }
hr { border: none; border-top: 1px solid #ccc; margin: 2em 0; }
img { max-width: 100%; }

.toc { margin: 1.5em 0; padding: 1em; background: #fafafa; border: 1px solid #ddd; border-radius: 4px; }
.toc h2 { margin-top: 0; font-size: 14pt; }
.toc ul { list-style: none; padding-left: 1.2em; }
.toc li { margin: 0.3em 0; }
.toc a { color: #2c3e50; }
"""

MODERN = """
/* Modern -- clean sans-serif, blue accents, contemporary feel */
@page {
    size: A4;
    margin: 2cm;
    @bottom-right {
        content: counter(page);
        font-size: 9pt;
        color: #94a3b8;
    }
}

body {
    font-family: "Helvetica Neue", "Arial", "Segoe UI", sans-serif;
    font-size: 11pt;
    line-height: 1.7;
    color: #1e293b;
}

h1, h2, h3, h4, h5, h6 {
    font-weight: 700;
    color: #0f172a;
    margin-top: 1.5em;
    margin-bottom: 0.5em;
    page-break-after: avoid;
}

h1 {
    font-size: 26pt;
    border-bottom: 3px solid #3b82f6;
    padding-bottom: 0.3em;
}

h2 {
    font-size: 20pt;
    color: #1e40af;
}

h3 { font-size: 15pt; color: #2563eb; }

p { margin: 0.7em 0; }

blockquote {
    border-left: 4px solid #3b82f6;
    margin: 1em 0;
    padding: 0.6em 1.2em;
    background: #eff6ff;
    color: #1e40af;
    border-radius: 0 6px 6px 0;
}

code {
    font-family: "SF Mono", "Fira Code", "Consolas", monospace;
    font-size: 9.5pt;
    background: #f1f5f9;
    padding: 0.15em 0.4em;
    border-radius: 4px;
    color: #be185d;
}

pre {
    background: #1e293b;
    color: #e2e8f0;
    border-radius: 8px;
    padding: 1.2em;
    overflow-x: auto;
    page-break-inside: avoid;
}

pre code { background: none; color: inherit; padding: 0; }

table {
    border-collapse: collapse;
    width: 100%;
    margin: 1em 0;
    page-break-inside: avoid;
}

th, td {
    border: 1px solid #e2e8f0;
    padding: 0.6em 0.8em;
    text-align: left;
}

th { background: #3b82f6; color: white; font-weight: 600; }
tr:nth-child(even) { background: #f8fafc; }

a { color: #3b82f6; text-decoration: none; }
a:hover { text-decoration: underline; }
hr { border: none; border-top: 2px solid #e2e8f0; margin: 2em 0; }
img { max-width: 100%; border-radius: 6px; }

.toc {
    margin: 1.5em 0;
    padding: 1.2em 1.5em;
    background: #f8fafc;
    border-left: 4px solid #3b82f6;
    border-radius: 0 8px 8px 0;
}
.toc h2 { margin-top: 0; font-size: 15pt; color: #1e40af; }
.toc ul { list-style: none; padding-left: 1.2em; }
.toc li { margin: 0.35em 0; }
.toc a { color: #3b82f6; font-weight: 500; }
"""

MINIMAL = """
/* Minimal -- clean, restrained, generous whitespace */
@page {
    size: A4;
    margin: 3cm;
    @bottom-center {
        content: counter(page);
        font-size: 8pt;
        color: #bbb;
    }
}

body {
    font-family: "Helvetica", "Arial", sans-serif;
    font-size: 11pt;
    line-height: 1.9;
    color: #333;
    max-width: 100%;
}

h1, h2, h3, h4, h5, h6 {
    font-weight: 300;
    color: #111;
    margin-top: 2em;
    margin-bottom: 0.5em;
    page-break-after: avoid;
}

h1 { font-size: 28pt; letter-spacing: -0.5px; }
h2 { font-size: 20pt; }
h3 { font-size: 14pt; font-weight: 400; }

p { margin: 1em 0; }

blockquote {
    border-left: 2px solid #ddd;
    margin: 1.5em 0;
    padding: 0.5em 1.5em;
    color: #777;
}

code {
    font-family: "Menlo", "Consolas", monospace;
    font-size: 9.5pt;
    background: #f9f9f9;
    padding: 0.1em 0.3em;
    border-radius: 2px;
}

pre {
    background: #f9f9f9;
    border: 1px solid #eee;
    border-radius: 3px;
    padding: 1.2em;
    overflow-x: auto;
    page-break-inside: avoid;
}

pre code { background: none; padding: 0; }

table {
    border-collapse: collapse;
    width: 100%;
    margin: 1.5em 0;
    page-break-inside: avoid;
}

th, td {
    border-bottom: 1px solid #eee;
    padding: 0.6em 0.8em;
    text-align: left;
}

th { font-weight: 600; border-bottom: 2px solid #ccc; }

a { color: #333; text-decoration: underline; }
hr { border: none; border-top: 1px solid #eee; margin: 3em 0; }
img { max-width: 100%; }

.toc { margin: 2em 0; padding: 1em 0; border-top: 1px solid #eee; border-bottom: 1px solid #eee; }
.toc h2 { margin-top: 0; font-size: 13pt; font-weight: 400; color: #999; text-transform: uppercase; letter-spacing: 1px; }
.toc ul { list-style: none; padding-left: 0; }
.toc li { margin: 0.4em 0; }
.toc a { color: #333; text-decoration: none; }
"""

DARK = """
/* Dark -- dark background, light text, ideal for screen-oriented PDFs */
@page {
    size: A4;
    margin: 2cm;
    background: #0d1117;
    @bottom-center {
        content: counter(page);
        font-size: 9pt;
        color: #484f58;
    }
}

body {
    font-family: "Segoe UI", "Helvetica Neue", "Arial", sans-serif;
    font-size: 11pt;
    line-height: 1.7;
    color: #c9d1d9;
    background: #0d1117;
}

h1, h2, h3, h4, h5, h6 {
    color: #e6edf3;
    font-weight: 600;
    margin-top: 1.5em;
    margin-bottom: 0.5em;
    page-break-after: avoid;
}

h1 {
    font-size: 26pt;
    border-bottom: 2px solid #30363d;
    padding-bottom: 0.3em;
}

h2 { font-size: 20pt; border-bottom: 1px solid #21262d; padding-bottom: 0.2em; }
h3 { font-size: 15pt; color: #58a6ff; }

p { margin: 0.7em 0; }

blockquote {
    border-left: 4px solid #3b82f6;
    margin: 1em 0;
    padding: 0.5em 1em;
    background: #161b22;
    color: #8b949e;
}

code {
    font-family: "Fira Code", "Consolas", monospace;
    font-size: 9.5pt;
    background: #161b22;
    padding: 0.15em 0.4em;
    border-radius: 4px;
    color: #f0883e;
}

pre {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 6px;
    padding: 1.2em;
    overflow-x: auto;
    page-break-inside: avoid;
}

pre code { background: none; color: #c9d1d9; padding: 0; }

table {
    border-collapse: collapse;
    width: 100%;
    margin: 1em 0;
    page-break-inside: avoid;
}

th, td {
    border: 1px solid #30363d;
    padding: 0.6em 0.8em;
    text-align: left;
}

th { background: #161b22; color: #e6edf3; font-weight: 600; }
tr:nth-child(even) { background: #0d1117; }
tr:nth-child(odd) { background: #161b22; }

a { color: #58a6ff; text-decoration: none; }
hr { border: none; border-top: 1px solid #30363d; margin: 2em 0; }
img { max-width: 100%; border-radius: 6px; }

.toc {
    margin: 1.5em 0;
    padding: 1.2em 1.5em;
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 6px;
}
.toc h2 { margin-top: 0; font-size: 15pt; color: #58a6ff; }
.toc ul { list-style: none; padding-left: 1.2em; }
.toc li { margin: 0.35em 0; }
.toc a { color: #58a6ff; }
"""

THEMES: Dict[str, str] = {
    "academic": ACADEMIC,
    "modern": MODERN,
    "minimal": MINIMAL,
    "dark": DARK,
}


def get_theme_css(theme: str) -> str:
    """Retrieve CSS for a theme by name or load from a file path.

    Args:
        theme: A built-in theme name ('academic', 'modern', 'minimal', 'dark')
               or an absolute/relative path to a custom CSS file.

    Returns:
        CSS string.

    Raises:
        ValueError: If the theme name is unknown and the path does not exist.
    """
    if theme in THEMES:
        return THEMES[theme]

    css_path = Path(theme)
    if css_path.is_file():
        return css_path.read_text(encoding="utf-8")

    available = ", ".join(sorted(THEMES.keys()))
    raise ValueError(
        f"Unknown theme '{theme}'. "
        f"Available built-in themes: {available}. "
        f"Or provide a path to a custom CSS file."
    )


def list_themes() -> Dict[str, str]:
    """Return a mapping of theme names to short descriptions."""
    return {
        "academic": "Serif fonts, wide margins, print-friendly -- ideal for papers and reports",
        "modern": "Sans-serif, blue accents, contemporary feel -- great for documentation",
        "minimal": "Clean and restrained with generous whitespace -- good for any content",
        "dark": "Dark background with light text -- best for screen-oriented PDFs",
    }
