import csv
import json
from pathlib import Path
from sys import argv


def load_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def load_json(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    return json.loads(text)