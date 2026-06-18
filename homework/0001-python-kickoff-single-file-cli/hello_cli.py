from sys import argv

def build_message(name: str, goal: str) -> str:
    return f"Hello {name}! Today we will learn Python for {goal}."

def main():

    name = argv[1]
    goal = argv[2]
    message = build_message(name, goal)
    print(message)

if __name__ == "__main__":
    main()