# Lesson 04 Homework

Create `word_count.py` in this directory.

Run these checks before submitting:

```bash
python homework/0004-python-dicts-word-count/word_count.py Python cli python CLI
python homework/0004-python-dicts-word-count/word_count.py "Python," "python!" "tools"
python homework/0004-python-dicts-word-count/word_count.py
```

Expected behavior:

- Case-insensitive counting: `Python` and `python` count as the same word.
- Common trailing punctuation is stripped.
- Output starts with `Word Count` when words exist.
- With no words, output `No words provided.`
