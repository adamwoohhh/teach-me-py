# Lesson 07 Homework

Create these files in this directory:

- `rank_table.py`
- `scores.csv`

Run these checks before submitting:

```bash
python homework/0007-python-csv-rank-table/rank_table.py homework/0007-python-csv-rank-table/scores.csv --top 3
python homework/0007-python-csv-rank-table/rank_table.py homework/0007-python-csv-rank-table/scores.csv
```

Expected behavior:

- The script reads `scores.csv`.
- The output starts with `Rank Table`.
- Rows are sorted by `score` from high to low.
- `--top 3` outputs three ranked rows.
- Without `--top`, the script outputs five ranked rows.
