def run_todo():
    tasks = []

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. View tasks  2. Add task  3. Remove task  4. Exit")
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            if not tasks:
                print("Your list is empty.")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

        elif choice == "2":
            new_task = input("Enter the task: ")
            tasks.append(new_task)
            print("Task added!")

        elif choice == "3":
            try:
                task_num = int(input("Enter task number to remove: "))
                removed = tasks.pop(task_num - 1)
                print(f"Removed: {removed}")
            except (ValueError, IndexError):
                print("Invalid task number.")

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    run_todo()
