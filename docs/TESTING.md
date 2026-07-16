# Testing

## Requirements

- `pytest`

## Install dev deps

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install pytest
```

## Run tests

```bash
pytest -q
```

## Notes

- Graphviz is optional; `renderer_available()` is tested for boolean return.
- Tests cover parser block extraction, frontmatter skipping, DOT rendering, and language detection.
