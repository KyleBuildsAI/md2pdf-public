"""Table of contents extraction from Markdown headings."""

import re
from dataclasses import dataclass
from typing import List


@dataclass
class TocEntry:
    """A single heading entry in the table of contents."""
    level: int
    text: str
    slug: str


def _slugify(text: str) -> str:
    """Convert heading text to a URL-friendly slug."""
    slug = text.lower().strip()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[\s]+", "-", slug)
    slug = re.sub(r"-+", "-", slug)
    return slug.strip("-")


def extract_headings(source: str) -> List[TocEntry]:
    """Parse Markdown source and extract all ATX-style headings.

    Args:
        source: Raw Markdown text.

    Returns:
        Ordered list of TocEntry objects.
    """
    entries: List[TocEntry] = []
    heading_pattern = re.compile(r"^(#{1,6})\s+(.+?)(?:\s+#*)?$", re.MULTILINE)
    in_code_block = False

    for line in source.splitlines():
        stripped = line.strip()

        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue

        if in_code_block:
            continue

        match = heading_pattern.match(line)
        if match:
            level = len(match.group(1))
            text = match.group(2).strip()
            # Strip inline Markdown formatting for clean display
            clean_text = re.sub(r"[*_`~]", "", text)
            entries.append(TocEntry(
                level=level,
                text=clean_text,
                slug=_slugify(clean_text),
            ))

    return entries


def extract_toc_html(source: str) -> str:
    """Generate an HTML table of contents block from Markdown source.

    Produces a nested unordered list wrapped in a div with class 'toc'.
    Each entry links to the corresponding heading anchor.

    Args:
        source: Raw Markdown text.

    Returns:
        HTML string for the table of contents.
    """
    headings = extract_headings(source)
    if not headings:
        return ""

    min_level = min(h.level for h in headings)

    lines: List[str] = [
        '<div class="toc">',
        "<h2>Table of Contents</h2>",
    ]

    prev_level = min_level
    open_lists = 0

    for heading in headings:
        current = heading.level - min_level

        while open_lists < current + 1:
            lines.append("<ul>")
            open_lists += 1

        while open_lists > current + 1:
            lines.append("</ul>")
            open_lists -= 1

        lines.append(
            f'<li><a href="#{heading.slug}">{heading.text}</a></li>'
        )

    while open_lists > 0:
        lines.append("</ul>")
        open_lists -= 1

    lines.append("</div>")

    return "\n".join(lines)
