import argparse
import json
from pathlib import Path

from .loader import load_csv, load_json
from .summary import summarize_tasks, summarize_expenses
from .render import build_markdown_report

def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Search Markdown notes.")
    parser.add_argument("data_dir", type=Path, help="Path to data directory")
    parser.add_argument("output_path", type=Path, help="Path to output report")
    parser.add_argument("--dry-run", action="store_true", help="Print the report instead of saving to file")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    tasks = load_csv(args.data_dir / "tasks.csv")
    expenses = load_json(args.data_dir / "expenses.json")
    task_summary = summarize_tasks(tasks)
    expense_summary = summarize_expenses(expenses)
    report = build_markdown_report(task_summary, expense_summary)
    if args.dry_run:
        print(json.dumps(report, indent=2))
    else:
        args.output_path.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()