"""Graphviz-based diagram wiring."""
from __future__ import annotations

from pathlib import Path
from typing import Iterable


def render_mermaid_suggestion(block_name: str) -> str:
    return f"%% Mermaid block detected: {block_name!r}. Export to a .mmd file when possible.\n"


def render_dot(block_name: str, body: str) -> str:
    sanitized = block_name.replace(" ", "_").replace("-", "_")
    lines = [
        f'digraph "{sanitized}" {{',
        '  rankdir=LR;',
        '  node [style="rounded", shape=box];',
    ]
    for raw_line in body.splitlines():
        stripped = raw_line.strip()
        if stripped and not stripped.startswith("```"):
            lines.append(f"  {stripped}")
    lines.append("}")
    return "\n".join(lines)


def write_dot_file(path: Path, body: str) -> Path:
    path.write_text(body, encoding="utf-8")
    return path


def renderer_available() -> bool:
    try:
        import subprocess
        subprocess.run(["dot", "-V"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return True
    except Exception:
        return False


__all__ = ["render_dot", "render_mermaid_suggestion", "renderer_available", "write_dot_file"]
