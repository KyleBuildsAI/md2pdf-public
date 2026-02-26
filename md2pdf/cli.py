"""Command-line interface for md2pdf."""

import sys
import time
from pathlib import Path
from typing import Optional

import typer

from . import __version__
from .converter import convert_file
from .themes import list_themes, THEMES

app = typer.Typer(
    name="md2pdf",
    help="Convert Markdown files to beautifully styled PDFs.",
    add_completion=False,
)


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"md2pdf v{__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        "-v",
        help="Show version and exit.",
        callback=_version_callback,
        is_eager=True,
    ),
) -> None:
    """md2pdf -- Markdown to styled PDF converter."""


@app.command()
def convert(
    file: Path = typer.Argument(
        ...,
        help="Path to the Markdown file to convert.",
        exists=True,
        readable=True,
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output",
        "-o",
        help="Output PDF path. Defaults to the input filename with .pdf extension.",
    ),
    theme: str = typer.Option(
        "modern",
        "--theme",
        "-t",
        help="Theme name (academic, modern, minimal, dark) or path to custom CSS.",
    ),
    toc: bool = typer.Option(
        False,
        "--toc",
        help="Include a table of contents at the beginning.",
    ),
    highlight: str = typer.Option(
        "monokai",
        "--highlight",
        "-H",
        help="Pygments syntax highlighting style (e.g., monokai, github-dark, one-dark).",
    ),
    watch: bool = typer.Option(
        False,
        "--watch",
        "-w",
        help="Watch the file for changes and re-convert automatically.",
    ),
) -> None:
    """Convert a Markdown file to a styled PDF."""
    out_path = str(output) if output else None

    try:
        convert_file(
            input_path=str(file),
            output_path=out_path,
            theme=theme,
            include_toc=toc,
            highlight_style=highlight,
        )
    except ValueError as exc:
        typer.echo(f"Error: {exc}", err=True)
        raise typer.Exit(code=1)
    except Exception as exc:
        typer.echo(f"Conversion failed: {exc}", err=True)
        raise typer.Exit(code=1)

    actual_output = out_path or str(file.with_suffix(".pdf"))
    typer.echo(f"Converted: {file} -> {actual_output}")

    if watch:
        _watch_and_convert(
            file=file,
            output=out_path,
            theme=theme,
            toc=toc,
            highlight=highlight,
        )


def _watch_and_convert(
    file: Path,
    output: Optional[str],
    theme: str,
    toc: bool,
    highlight: str,
) -> None:
    """Watch a Markdown file for changes and re-convert on modification."""
    try:
        from watchdog.observers import Observer
        from watchdog.events import FileSystemEventHandler, FileModifiedEvent
    except ImportError:
        typer.echo(
            "Error: watchdog is required for --watch. "
            "Install it with: pip install watchdog",
            err=True,
        )
        raise typer.Exit(code=1)

    class MarkdownHandler(FileSystemEventHandler):
        def on_modified(self, event: FileModifiedEvent) -> None:
            if not isinstance(event, FileModifiedEvent):
                return
            if Path(event.src_path).resolve() != file.resolve():
                return

            typer.echo(f"File changed, reconverting...")
            try:
                convert_file(
                    input_path=str(file),
                    output_path=output,
                    theme=theme,
                    include_toc=toc,
                    highlight_style=highlight,
                )
                actual_output = output or str(file.with_suffix(".pdf"))
                typer.echo(f"Updated: {actual_output}")
            except Exception as exc:
                typer.echo(f"Reconversion failed: {exc}", err=True)

    observer = Observer()
    handler = MarkdownHandler()
    observer.schedule(handler, str(file.parent), recursive=False)
    observer.start()

    typer.echo(f"Watching {file} for changes (Ctrl+C to stop)...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        typer.echo("\nStopped watching.")

    observer.join()


@app.command(name="themes")
def themes_command() -> None:
    """List all available built-in themes."""
    theme_info = list_themes()
    typer.echo("Available themes:\n")
    for name, description in theme_info.items():
        typer.echo(f"  {name:<12} {description}")
    typer.echo(
        "\nUse a theme with: md2pdf convert FILE --theme <name>"
    )
    typer.echo("Or provide a path to a custom CSS file: md2pdf convert FILE --theme ./my-theme.css")
