class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

    def __str__(self):
        status = "✓" if self.done else "✗"
        return f"{self.title} [{status}]"


tasks = []


def load_tasks():
    try:
        with open("tasks.txt", "r") as f:
            for line in f:
                title, done = line.strip().split("|")
                task = Task(title)
                task.done = done == "True"
                tasks.append(task)
    except FileNotFoundError:
        pass


def save_tasks():
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(f"{task.title}|{task.done}\n")


def add_task():
    title = input("Enter task: ")
    tasks.append(Task(title))
    print("Task added.\n")


def view_tasks():
    if not tasks:
        print("No tasks yet.\n")
        return

    for i, task in enumerate(tasks):
        print(f"{i + 1}. {task}")
    print()


def mark_done():
    view_tasks()
    try:
        num = int(input("Enter task number to mark done: "))
        tasks[num - 1].done = True
        print("Task marked as complete.\n")
    except:
        print("Invalid input.\n")


def delete_task():
    view_tasks()
    try:
        num = int(input("Enter task number to delete: "))
        tasks.pop(num - 1)
        print("Task deleted.\n")
    except:
        print("Invalid input.\n")


def main():
    load_tasks()

    while True:
        print("---- TASK MANAGER ----")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Complete")
        print("4. Delete Task")
        print("5. Save & Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            save_tasks()
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()