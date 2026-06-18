from weekly_report.loader import load_csv, load_json


def test_load_tasks(tmp_path):
    tasks_csv = tmp_path / "tasks.csv"
    tasks_csv.write_text("task,status\nTask 1,Done\nTask 2,In Progress\n", encoding="utf-8")

    tasks = load_csv(tasks_csv)
    assert len(tasks) == 2
    assert tasks[0]["task"] == "Task 1"
    assert tasks[0]["status"] == "Done"
    assert tasks[1]["task"] == "Task 2"
    assert tasks[1]["status"] == "In Progress"


def test_load_expenses(tmp_path):
    expenses_json = tmp_path / "expenses.json"
    expenses_json.write_text('[{"category": "food", "amount": 20.5}, {"category": "transport", "amount": 15.0}]', encoding="utf-8")

    expenses = load_json(expenses_json)
    assert len(expenses) == 2
    assert expenses[0]["category"] == "food"
    assert expenses[0]["amount"] == 20.5
    assert expenses[1]["category"] == "transport"
    assert expenses[1]["amount"] == 15.0