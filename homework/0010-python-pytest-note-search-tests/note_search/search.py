from pathlib import Path


def find_mds(dir: Path):
    return sorted(dir.glob("*.md"))


def search_file(path: Path, query: str) -> list[str]:
    matches = []
    lines = path.read_text(encoding="utf-8").splitlines()
    for line_number, line in enumerate(lines, start=1):
        if query.lower() in line.lower():
            matches.append({
                "path": str(path),
                "line_number": line_number,
                "line": line.strip(),
            })
    return matches


def search_notes(dir: Path, query: str):
    results = []
    for path in find_mds(dir):
        results.extend(search_file(path, query))
    return results