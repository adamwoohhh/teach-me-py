def build_markdown_report(task_summary: dict, expense_summary: dict):
    if not task_summary or not expense_summary:
        return "# Weekly Report\n\nNo data available.\n"
    
    lines = ["# Weekly Report"]
    
    lines.append("## Task Summary")
    for key, value in task_summary.items():
        lines.append(f"- {key.capitalize()}: {value}")

    lines.append("## Expense Summary")
    for key, value in expense_summary.items():
        lines.append(f"- {key.capitalize()}: ${value:.2f}")

    return "\n".join(lines) + "\n"