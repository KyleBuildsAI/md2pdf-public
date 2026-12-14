# md2pdf

AI-assisted prototype &middot; [Download source](https://github.com/KyleBuildsAI/md2pdf-public/archive/refs/heads/main.zip)

Run the setup commands from the extracted project folder in a Python virtual environment.

Convert Markdown to beautifully styled PDFs with themes, code highlighting, and table of contents.

## Features

- **Multiple themes** -- Academic (serif, wide margins), Modern (sans-serif, blue accents), Minimal (clean whitespace), Dark (dark background)
- **Syntax highlighting** -- Powered by Pygments with full style support (monokai, github-dark, and more)
- **Table of contents** -- Automatic TOC generation from Markdown headings
- **Markdown extensions** -- Tables, fenced code blocks, footnotes, definition lists, attribute lists
- **File watching** -- Auto-reconvert on file changes during editing
- **Custom themes** -- Load your own CSS files for full control over styling

## Installation

```bash
pip install -r requirements.txt
pip install -e .
```

### System Dependencies

WeasyPrint requires some system libraries. On Debian/Ubuntu:

```bash
sudo apt install libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev libcairo2
```

## Usage

### Basic Conversion

```bash
md2pdf convert document.md
```

This produces `document.pdf` using the default **modern** theme.

### Choose a Theme

```bash
md2pdf convert document.md --theme academic
md2pdf convert document.md --theme minimal
md2pdf convert document.md --theme dark
```

### Custom Output Path

```bash
md2pdf convert document.md -o output/report.pdf
```

### Include Table of Contents

```bash
md2pdf convert document.md --toc
```

### Change Syntax Highlighting Style

```bash
md2pdf convert document.md --highlight github-dark
md2pdf convert document.md --highlight one-dark
```

### Watch Mode

Automatically reconvert when the file changes:

```bash
md2pdf convert document.md --watch
```

### List Available Themes

```bash
md2pdf themes
```

### Use a Custom CSS Theme

```bash
md2pdf convert document.md --theme ./my-custom-theme.css
```

## Python API

```python
from md2pdf.converter import convert, convert_file

# Convert a string
pdf_bytes = convert(
    source="# Hello\n\nWorld",
    output_path="output.pdf",
    theme="modern",
    include_toc=True,
    highlight_style="monokai",
)

# Convert a file
convert_file(
    input_path="document.md",
    output_path="document.pdf",
    theme="academic",
    include_toc=True,
)
```

## Themes

| Theme | Description |
|-------|-------------|
| `academic` | Serif fonts, wide margins, print-friendly -- ideal for papers and reports |
| `modern` | Sans-serif, blue accents, contemporary feel -- great for documentation |
| `minimal` | Clean and restrained with generous whitespace -- good for any content |
| `dark` | Dark background with light text -- best for screen-oriented PDFs |

## License

MIT
