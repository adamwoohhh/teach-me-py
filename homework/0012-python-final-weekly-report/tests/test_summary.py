from weekly_report.summary import summarize_tasks, summarize_expenses


def test_summarize_tasks():
    tasks = [
        {"task": "Task 1", "status": "DONE", "hours": "2"},
        {"task": "Task 2", "status": "done", "hours": "3"},
        {"task": "Task 3", "status": "TODO", "hours": "1.5"},
        {"task": "Task 4", "status": "SKIP", "hours": "0"},
    ]
    summary = summarize_tasks(tasks)
    print(summary)
    assert summary["Total"] == 4
    assert summary["DONE"] == 1
    assert summary["TODO"] == 1
    assert summary["SKIP"] == 1
    assert summary["Hours"] == 6.5


def test_summarize_tasks_empty():
    tasks = []
    summary = summarize_tasks(tasks)
    assert summary["Total"] == 0
    assert summary["DONE"] == 0
    assert summary["TODO"] == 0
    assert summary["SKIP"] == 0
    assert summary["Hours"] == 0.0


def test_summarize_expenses_empty():
    expenses = []
    summary = summarize_expenses(expenses)
    assert summary["Total"] == 0.0


def test_summarize_expenses():
    expenses = [
        {"category": "food", "amount": 20.5},
        {"category": "transport", "amount": 15.0},
        {"category": "food", "amount": 10.0},
    ]
    summary = summarize_expenses(expenses)
    assert summary["food"] == 30.5
    assert summary["transport"] == 15.0
    assert summary["Total"] == 45.5