# Lesson 05 Homework

Create these files in this directory:

- `md_summary.py`
- `sample.md`

Run this check before submitting:

```bash
python homework/0005-python-files-md-summary/md_summary.py homework/0005-python-files-md-summary/sample.md homework/0005-python-files-md-summary/summary.txt
cat homework/0005-python-files-md-summary/summary.txt
```

Expected behavior:

- The script reads `sample.md`.
- The script writes `summary.txt`.
- The summary starts with `Markdown Summary`.
- The summary includes heading count, TODO count, non-empty line count, and a list of headings.
