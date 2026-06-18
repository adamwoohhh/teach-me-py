import argparse
import json
from pathlib import Path

from .search import search_notes


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Search Markdown notes.")
    parser.add_argument("notes_dir", type=Path, help="Directory containing Markdown notes")
    parser.add_argument("keyword", help="Keyword to search for")
    parser.add_argument("--limit", type=int, default=5, help="Limit the number of search results")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")
    return parser.parse_args(argv)


def limit_results(results, limit):
    return results[:limit]


def build_text_report(results):
    if not results:
        return "No matches found.\n"

    lines = ["Search Results"]
    for result in results:
        lines.append(f"{result['path']}:{result['line_number']}: {result['line']}")
    return "\n".join(lines) + "\n"


def build_json_report(results):
    return json.dumps(results, indent=2) + "\n"


def main(argv=None):
    args = parse_args(argv)
    results = search_notes(Path(args.notes_dir), args.keyword)
    limited_results = limit_results(results, args.limit)
    if args.json:
        print(build_json_report(limited_results), end="")
    else:
        print(build_text_report(limited_results), end="")


if __name__ == "__main__":
    main()