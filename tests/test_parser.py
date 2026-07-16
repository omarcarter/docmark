"""Tests for parser and renderer."""

from pathlib import Path

import pytest

from diagrams.parser import _guess_language, parse_markdown_file, parse_markdown_stream
from diagrams.renderer import render_dot, renderer_available


def test_guess_language_mermaid():
    assert _guess_language("mermaid") == "mermaid"
    assert _guess_language("mermaid flowchart") == "mermaid"


def test_guess_language_dot():
    assert _guess_language("flowchart") == "dot"
    assert _guess_language("graph LR") == "dot"
    assert _guess_language("my-diagram.dot") == "dot"


def test_parse_inline_mermaid():
    md = """# Docs\n\nSome intro.\n\n## mermaid\n\n```mermaid\ngraph LR\n  A --> B\n```\n"""
    blocks = parse_markdown_stream(md.splitlines())
    assert len(blocks) == 2
    assert blocks[0].name == "Docs"
    assert blocks[1].name == "mermaid"
    assert "graph LR" in blocks[1].content


def test_parse_frontmatter_ignored():
    md = '---\nfoo: bar\n---\n\n# Title\n\nbody\n'
    blocks = parse_markdown_stream(md.splitlines())
    assert blocks[0].name == "Title"
    assert "body" in blocks[0].content


def test_render_dot_outputs_valid_graph(monkeypatch, tmp_path: Path):
    rendered = render_dot("foo.dot", "A -> B")
    assert 'digraph "foo" {' in rendered
    assert '  rankdir=LR;' in rendered
    assert "  A -> B" in rendered


def test_renderer_available_returns_bool():
    result = renderer_available()
    assert isinstance(result, bool)
