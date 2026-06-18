def summarize_tasks(tasks) -> dict:
    stats = {"Total": 0, "DONE": 0, "TODO": 0, "SKIP": 0, "Hours": 0.0}
    for task in tasks:
        # status = task["status"].strip().lower()
        status = task["status"].strip()
        stats["Total"] = stats["Total"] + 1
        stats["Hours"] = stats["Hours"] + float(task["hours"])
        if status in stats:
            stats[status] = stats[status] + 1
    return stats


def summarize_expenses(expenses) -> dict:
    totals = {"Total": 0.0}
    for expense in expenses:
        category = expense["category"].strip().lower()
        amount = float(expense["amount"])
        totals[category] = totals.get(category, 0.0) + amount
        totals["Total"] = totals["Total"] + float(amount)
    return totals