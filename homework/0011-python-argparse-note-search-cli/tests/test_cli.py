import json

from note_search.__main__ import parse_args, limit_results, build_json_report


def test_parse_args():
    args = parse_args(["/path/to/notes", "keyword", "--limit", "10", "--json"])
    assert str(args.notes_dir) == "/path/to/notes"
    assert args.keyword == "keyword"
    assert args.limit == 10
    assert args.json is True


def test_limit_results():
    results = [
        {"path": "note1.md", "line_number": 1, "line": "This is a test note."},
        {"path": "note2.md", "line_number": 2, "line": "Another test note."},
        {"path": "note3.md", "line_number": 3, "line": "More notes here."},
    ]
    limited = limit_results(results, 2)
    assert len(limited) == 2
    assert limited[0]["path"] == "note1.md"
    assert limited[1]["path"] == "note2.md"


def test_build_json_report():
    results = [
        {"path": "note1.md", "line_number": 1, "line": "This is a test note."},
        {"path": "note2.md", "line_number": 2, "line": "Another test note."},
    ]
    json_report = build_json_report(results)
    expected = json.dumps(results, indent=2) + "\n"
    assert json_report == expected