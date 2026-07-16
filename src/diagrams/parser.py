"""Parser utilities for markdown-driven documentation descriptions."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Block:
    """A named section parsed from a Markdown file."""

    name: str
    content: str


_HEADING_RE = re.compile(r"^#+\s+(?P<name>.+)$")
_FENCE_RE = re.compile(r"^```")
_FRONTMATTER_MARK = "---"


def _guess_language(block_name: str) -> str:
    lowered = block_name.lower()
    if lowered.startswith("mermaid"):
        return "mermaid"
    if lowered.endswith("dot"):
        return "dot"
    return "markdown"


def parse_markdown_stream(lines: Iterable[str]) -> list[Block]:
    """Convert a Markdown stream into heading-delimited blocks.

    YAML frontmatter is skipped automatically. Code fences are preserved
    inside sections instead of splitting them.
    """
    lines = list(lines)
    blocks: list[Block] = []
    current_name = "preamble"
    current_parts: list[str] = []
    in_code = False
    in_frontmatter = False

    for raw_line in lines:
        line = raw_line.rstrip("\n")
        stripped = line.strip()
        if stripped == _FRONTMATTER_MARK:
            in_frontmatter = not in_frontmatter
            continue
        if in_frontmatter:
            continue

        fence_match = _FENCE_RE.match(line)
        if fence_match and not in_code:
            in_code = True
            current_parts.append(line)
            continue
        if fence_match and in_code:
            in_code = False
            current_parts.append(line)
            continue
        if in_code:
            current_parts.append(line)
            continue

        heading_match = _HEADING_RE.match(line)
        if heading_match:
            if current_parts or current_name != "preamble":
                blocks.append(
                    Block(
                        name=current_name,
                        content="\n".join(current_parts).strip("\n") or "",
                    )
                )
            current_name = heading_match.group("name").strip()
            current_parts = []
            continue

        current_parts.append(line)

    if current_parts or current_name != "preamble":
        blocks.append(
            Block(
                name=current_name,
                content="\n".join(current_parts).strip("\n") or "",
            )
        )
    return blocks


def parse_markdown_file(path: Path) -> list[Block]:
    """Parse marked sections from a Markdown file on disk."""
    return parse_markdown_stream(path.read_text(encoding="utf-8").splitlines())


__all__ = ["Block", "_guess_language", "parse_markdown_file", "parse_markdown_stream"]
