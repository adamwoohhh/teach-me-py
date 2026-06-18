from pathlib import Path
from sys import argv


def analyze_markdown(text: str):
    lines = text.splitlines()
    headings = []
    todo_count = 0
    non_empy_count = 0
    
    for line in lines:
        stripped_line = line.strip()
        
        if stripped_line:
            non_empy_count += 1
        if stripped_line.startswith("#"):
            headings.append(stripped_line)
        if "TODO" in stripped_line:
            todo_count = todo_count + 1

    return {
        "headings": headings,
        "todo_count": todo_count,
        "non_empty_count": non_empy_count
    }


def build_summary(stats):
    lines = [
        "Markdown Summary",
        f"Headings: {len(stats['headings'])}",
        f"TODOs: {stats['todo_count']}",
        f"Non-empty lines: {stats['non_empty_count']}",
    ]
    for heading in stats['headings']:
        lines.append(f"- {heading}")
    return "\n".join(lines) + "\n"


def main():
    input_path = Path(argv[1])
    output_path = Path(argv[2])
    text = input_path.read_text(encoding="utf-8")
    stats = analyze_markdown(text)
    summary = build_summary(stats)
    output_path.write_text(summary, encoding="utf-8")


if __name__ == "__main__":
    main()