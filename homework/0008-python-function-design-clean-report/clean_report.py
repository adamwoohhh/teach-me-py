from pathlib import Path
from sys import argv


def load_lines(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return text.splitlines()


def clean_lines(lines: list[str]) -> list[str]:
    cleaned = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        cleaned.append(stripped)
    return cleaned


def analyze_tasks(lines: list[str]) -> dict[str, int]:
    stats = {"todo": 0, "done": 0, "skip": 0, "unknown": 0}
    for line in lines:
        if line.startswith("TODO:"):
            stats["todo"] = stats["todo"] + 1
        elif line.startswith("DONE:"):
            stats["done"] = stats["done"] + 1
        elif line.startswith("SKIP:"):
            stats["skip"] = stats["skip"] + 1
        else:
            stats["unknown"] = stats["unknown"] + 1
    return stats


def build_report(stats):
    total = stats["todo"] + stats["done"] + stats["skip"] + stats["unknown"]
    lines = [
        "Clean Report",
        f"Total: {total}",
        f"TODO: {stats['todo']}",
        f"DONE: {stats['done']}",
        f"SKIP: {stats['skip']}",
        f"UNKNOWN: {stats['unknown']}",
    ]
    return "\n".join(lines) + "\n"


def main():
    input_path = Path(argv[1])
    output_path = Path(argv[2])
    raw_lines = load_lines(input_path)
    cleaned_lines = clean_lines(raw_lines)
    stats = analyze_tasks(cleaned_lines)
    output_path.write_text(build_report(stats), encoding="utf-8")


if __name__ == "__main__":
    main()