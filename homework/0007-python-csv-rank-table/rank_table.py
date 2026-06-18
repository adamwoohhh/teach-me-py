import csv
from pathlib import Path
from sys import argv


def load_rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def rank_rows(rows: list[dict], key="score") -> list[dict]:
    return sorted(rows, key=lambda row: float(row[key]), reverse=True)


def build_report(rows: list[dict], top: int) -> str:
    if not rows:
        return "No data provided."

    lines = ["Rank Table"]
    for index, row in enumerate(rows[:top], start=1):
        name = row["name"]
        score = float(row["score"])
        lines.append(f"{index}. {name} - {score:.1f}")
    return "\n".join(lines) + "\n"


def parse_top(args: list[str]) -> int:
    if "--top" not in args:
        return 5
    index = args.index("--top")
    return int(args[index + 1])


def main():
    input_path = Path(argv[1])
    top = parse_top(argv[2:])
    rows = load_rows(input_path)
    ranked_rows = rank_rows(rows)
    report = build_report(ranked_rows, top)
    print(report, end="")

if __name__ == "__main__":
    main()