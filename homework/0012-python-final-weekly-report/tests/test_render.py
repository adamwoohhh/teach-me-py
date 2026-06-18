from weekly_report.render import build_markdown_report


def test_build_markdown_report():
    task_summary =  {"Total": 0, "DONE": 0, "TODO": 0, "SKIP": 0, "Hours": 0.0}
    expense_summary = {"food": 20.5, "transport": 15.0}

    report = build_markdown_report(task_summary, expense_summary)
    assert "# Weekly Report" in report
    assert "## Task Summary" in report
    assert "- Total: 0" in report
    assert "## Expense Summary" in report
    assert "- Food: $20.50" in report
    assert "- Transport: $15.00" in report