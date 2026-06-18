# Lesson 09 Homework

Create this project structure:

```text
note_search/
  __init__.py
  __main__.py
  search.py
notes/
  python.md
  cli.md
  project.md
README.md
```

Run these checks before submitting:

```bash
cd homework/0009-python-modules-note-search
python -m note_search ./notes python
python -m note_search ./notes missingword
```

Expected behavior:

- Searching `python` prints `Search Results`.
- Each match includes file path, line number, and matching line.
- Searching is case-insensitive.
- Searching `missingword` prints `No matches found.`
- Search logic lives in `note_search/search.py`; command-line handling lives in `note_search/__main__.py`.
