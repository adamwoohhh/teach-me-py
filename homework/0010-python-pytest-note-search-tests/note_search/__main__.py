from pathlib import Path
from sys import argv

from .search import search_notes


def build_report(results):
    if not results:
        return "No matches found.\n"

    lines = ["Search Results"]
    for result in results:
        path = result["path"]
        line_number = result["line_number"]
        line = result["line"]
        lines.append(f"{path}:{line_number}: {line}")
    return "\n".join(lines) + "\n"


def main():
    notes_dir = Path(argv[1])
    keyword = argv[2]
    results = search_notes(notes_dir, keyword)
    print(build_report(results), end="")


if __name__ == "__main__":
    main()