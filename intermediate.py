import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def main():
    tasks = load_tasks()

    while True:
        print("\n--- PERSISTENT TO-DO ---")
        for i, t in enumerate(tasks, 1):
            status = "[x]" if t["done"] else "[ ]"
            print(f"{i}. {status} {t['title']}")

        action = input("\n(a)dd, (c)omplete, (d)elete, or (q)uit: ").lower()

        if action == "a":
            title = input("Task title: ")
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)

        elif action == "c":
            idx = int(input("Task number to toggle: ")) - 1
            if 0 <= idx < len(tasks):
                tasks[idx]["done"] = not tasks[idx]["done"]
                save_tasks(tasks)

        elif action == "d":
            idx = int(input("Task number to delete: ")) - 1
            if 0 <= idx < len(tasks):
                tasks.pop(idx)
                save_tasks(tasks)

        elif action == "q":
            break

if __name__ == "__main__":
    main()
