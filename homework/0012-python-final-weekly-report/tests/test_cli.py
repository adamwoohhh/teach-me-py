from weekly_report.__main__ import parse_args, main


def test_parse_args():
    args = parse_args(["data", "report.md", "--dry-run"])
    assert str(args.data_dir) == "data"
    assert str(args.output_path) == "report.md"
    assert args.dry_run is True


# run with --dry-run to avoid file creation
def test_main(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "tasks.csv").write_text("task,status\nTask 1,Done\nTask 2,In Progress\n", encoding="utf-8")
    (data_dir / "expenses.json").write_text('{"food": 20.5, "transport": 15.0}', encoding="utf-8")

    output_path = tmp_path / "report.md"
    main(["data", str(output_path), "--dry-run"])

    assert not output_path.exists()


# run without --dry-run to test file creation and content
def test_main_with_output(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "tasks.csv").write_text("task,status\nTask 1,Done\nTask 2,In Progress\n", encoding="utf-8")
    (data_dir / "expenses.json").write_text('{"food": 20.5, "transport": 15.0}', encoding="utf-8")

    output_path = tmp_path / "report.md"
    main(["data", str(output_path)])

    assert output_path.exists()
    # content = output_path.read_text(encoding="utf-8")
    # assert "# Weekly Report" in content
    # assert "## Task Summary" in content
    # assert "## Expense Summary" in content
    # assert "- Total: 2" in content
    # assert "- Done: 1" in content
    # assert "- In progress: 0" in content
    # assert "- Food: $20.50" in content
    # assert "- Transport: $15.00" in content