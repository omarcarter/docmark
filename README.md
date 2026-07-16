# Docmark

**Category:** Developer Tools / Documentation Automation Starter

`docmark` is a **Markdown-first CLI** that turns structured Markdown blocks into:

- normalized documentation output
- Graphviz `.dot` sources
- optional `.png` diagrams when Graphviz is installed

## Install

```bash
python -m venv .venv
. ./.venv/bin/activate
pip install -e .
```

## Usage

```bash
docmark render docs/README.md --output docs/GENERATED.md
docmark diagram docs/README.md
docmark check
```

## Features

- Parse heading-delimited Markdown files into named blocks
- Generate `.dot` outputs for flowchart-style headings
- Detect Mermaid sections and surface export hints
- Optional Graphviz-backed PNG rendering

## Example input

```markdown
# Architecture

An overview of the system.

## system-flow.dot

```dot
API -> Service -> Queue
Queue -> Worker -> Store
```
```

## Example output

```
docs/README.md_system-flow_dot.dot
docs/README.md_system-flow_dot.png  # when graphviz is installed
```

## Project structure

```
.
├── src/diagrams/
│   ├── __init__.py
│   ├── cli.py
│   ├── parser.py
│   └── renderer.py
├── tests/
│   ├── __init__.py
│   └── test_packmark.py
└── README.md
```

## Verification

Install dev deps and run:

```bash
pip install pytest
pytest
```

## Changelog

See `docs/CHANGELOG.md`.

## License

MIT
