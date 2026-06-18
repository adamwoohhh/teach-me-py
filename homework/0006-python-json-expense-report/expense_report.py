import json
from pathlib import Path
from sys import argv


def load_expenses(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    return json.loads(text)


def summary_category(records: list[dict]) -> dict[str, float]:
    totals = {}
    for record in records:
        category = record["category"].strip().lower()
        amount = float(record["amount"])
        if category not in totals:
            totals[category] = 0.0
        totals[category] += amount
    return totals


def build_report(totals: dict[str, float]) -> str:
    if not totals:
        return "No expenses provided."

    lines = ["Expense Report"]
    grand_total = 0.0
    for category, total in sorted(totals.items()):
        lines.append(f"{category}: ${total:.2f}")
        grand_total += total
    lines.append(f"Total: ${grand_total:.2f}")
    return "\n".join(lines) + "\n"


def main():
    input_path = Path(argv[1])
    records = load_expenses(input_path)
    totals = summary_category(records)
    report = build_report(totals)
    print(report, end="")

if __name__ == "__main__":
    main()