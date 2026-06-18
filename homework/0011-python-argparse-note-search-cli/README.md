# Lesson 11 Homework

Create or copy this project structure:

```text
note_search/
  __init__.py
  __main__.py
  search.py
notes/
  python.md
  cli.md
  project.md
tests/
  test_search.py
README.md
```

Run these checks before submitting:

```bash
cd homework/0011-python-argparse-note-search-cli
python -m note_search --help
python -m note_search ./notes python --limit 2
python -m note_search ./notes python --json --limit 2
python -m pytest
```

Expected behavior:

- `--help` shows `notes_dir`, `keyword`, `--limit`, and `--json`.
- `--limit 2` returns at most two matches.
- `--json` prints a JSON array.
- Tests cover argument parsing, limiting, JSON output, and core search behavior.
