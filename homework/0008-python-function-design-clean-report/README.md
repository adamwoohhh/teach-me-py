# Lesson 08 Homework

Create these files in this directory:

- `clean_report.py`
- `sample.txt`

Run this check before submitting:

```bash
python homework/0008-python-function-design-clean-report/clean_report.py homework/0008-python-function-design-clean-report/sample.txt homework/0008-python-function-design-clean-report/report.txt
cat homework/0008-python-function-design-clean-report/report.txt
```

Expected behavior:

- The script reads `sample.txt`.
- The script writes `report.txt`.
- The report starts with `Clean Report`.
- Empty lines are ignored.
- The report includes total, TODO, DONE, SKIP, and UNKNOWN counts.
