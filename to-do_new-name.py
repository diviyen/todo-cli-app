tasks = []

def add_task(task):
    tasks.append(task)
    print(f"Added: {task}")

def show_tasks():
    if not tasks:
        print("No tasks yet.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

while True:
    choice = input("Add task (a), Show tasks (s), Quit (q): ")
    if choice == "a":
        task = input("Enter a task: ")
        add_task(task)
    elif choice == "s":
        show_tasks()
    elif choice == "q":
        break
    else:
        print("Invalid choice.")

# todo.py FixComment
# here's another comment as per issues
