# Lesson 10 Homework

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

Run this check before submitting:

```bash
cd homework/0010-python-pytest-note-search-tests
python -m pytest
```

Expected behavior:

- At least four tests run.
- All tests pass.
- Tests use `tmp_path` for test data.
- Tests call functions from `note_search.search`.
- Tests cover Markdown discovery, case-insensitive search, result shape, and no-match behavior.
