from sys import argv

def build_todo_report(tasks: list[str]) -> str:
    if not tasks:
        return "No tasks provided."

    lines = ["Todo Report"]
    for i, task in enumerate(tasks, start=1):
        lines.append(f"{i}. [ ] {task}")
    return "\n".join(lines)


def main():
    tasks = argv[1:]
    report = build_todo_report(tasks)
    print(report)

if __name__ == "__main__":
    main()