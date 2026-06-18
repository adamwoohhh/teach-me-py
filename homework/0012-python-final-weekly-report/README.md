# Lesson 12 Homework

Create this final project:

```text
weekly_report/
  __init__.py
  __main__.py
  loader.py
  summary.py
  render.py
data/
  tasks.csv
  expenses.json
tests/
  test_summary.py
README.md
```

Run these checks before submitting:

```bash
cd homework/0012-python-final-weekly-report
python -m weekly_report data/ report.md
cat report.md
python -m pytest
```

Expected behavior:

- `report.md` starts with `# Weekly Report`.
- The report includes `## Task Summary` and `## Expense Summary`.
- Task status counts and total hours are correct.
- Expense category totals and grand total are correct.
- Tests cover the core summary functions.
