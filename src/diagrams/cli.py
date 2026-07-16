"""CLI for docmark."""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional

import click

from diagrams.parser import parse_markdown_file
from diagrams.renderer import (
    render_dot,
    render_mermaid_suggestion,
    renderer_available,
    write_dot_file,
)


@click.group()
@click.version_option()
def cli() -> None:
    pass


@cli.command()
@click.argument("source", type=click.Path(path_type=Path, exists=True))
@click.option("--output", "output_path", type=click.Path(path_type=Path), default=None)
def render(source: Path, output_path: Optional[Path]) -> None:
    blocks = parse_markdown_file(source)
    target = output_path or source.with_suffix(".doc.md")
    parts = []
    parts.append("# Docmark render\n")
    for block in blocks:
        lowered = block.name.lower()
        if "mermaid" in lowered or lowered.endswith(".mmd"):
            parts.append(f"## {block.name}\n")
            parts.append(render_mermaid_suggestion(block.name))
        elif lowered.endswith("dot") or lowered.startswith("flowchart") or lowered.startswith("graph"):
            parts.append(f"## {block.name}\n")
            parts.append(f"```dot\n{render_dot(block.name, block.content)}\n```\n")
        else:
            parts.append(f"## {block.name}\n\n{block.content}\n")
    target.write_text("\n".join(parts), encoding="utf-8")
    click.echo(f"Rendered {len(blocks)} block(s) to {target}")


@cli.command()
@click.argument("source", type=click.Path(path_type=Path, exists=True))
def diagram(source: Path) -> None:
    blocks = parse_markdown_file(source)
    stem = source.stem
    rendered = 0
    output_paths = []
    for block in blocks:
        lowered = block.name.lower()
        if lowered.endswith("dot") or lowered.startswith("flowchart") or lowered.startswith("graph"):
            sanitized = block.name.replace(" ", "_").replace("-", "_")
            dot = render_dot(block.name, block.content)
            out_path = source.with_name(f"{stem}_{sanitized}.dot")
            write_dot_file(out_path, dot)
            rendered += 1
            output_paths.append(str(out_path))
    if not renderer_available():
        click.echo("Rendered {0} DOT target(s), but `dot` is unavailable for PNG export.".format(rendered))
        for path in output_paths:
            click.echo(f" * {path}")
        return
    import subprocess

    png_paths = []
    failures = []
    for dot_path in output_paths:
        png_path = Path(dot_path).with_suffix(".png")
        res = subprocess.run(
            ["dot", "-Tpng", str(dot_path), "-o", str(png_path)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if res.returncode != 0:
            failures.append(dot_path)
        png_paths.append(str(png_path))
    if failures:
        click.echo(f"Failed to render: {', '.join(failures)}")
    else:
        click.echo(f"Rendered {rendered} diagram(s) to PNG:")
        for path in png_paths:
            click.echo(f" * {path}")


@cli.command()
def check() -> None:
    if renderer_available():
        click.echo("graphviz: installed")
    else:
        click.echo("graphviz: missing; install Graphviz and the Python `graphviz` package.")


if __name__ == "__main__":
    sys.exit(cli())
