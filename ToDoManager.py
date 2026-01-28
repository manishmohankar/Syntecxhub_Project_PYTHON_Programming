import json
import os

# Configuration
DATA_FILE = "todo_list.json"


def load_tasks():
    """Reads tasks from the JSON file. Handles missing or corrupt files."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        print("Error reading data file. Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Writes the current task list to the JSON file."""
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(tasks, file, indent=4)
    except IOError as e:
        print(f"Failed to save tasks: {e}")


def add_task(tasks):
    """Prompts user for task details and adds it to the list."""
    title = input("Enter task description: ").strip()
    tag = input("Enter a tag (e.g., Work, Personal) or leave blank: ").strip()

    if title:
        new_task = {
            "title": title,
            "done": False,
            "tag": tag if tag else "None"
        }
        tasks.append(new_task)
        save_tasks(tasks)
        print("Task added successfully!")
    else:
        print("Task title cannot be empty.")


def view_tasks(tasks):
    """Displays all tasks with their status and tags."""
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    print("\n--- YOUR TO-DO LIST ---")
    for idx, task in enumerate(tasks, start=1):
        status = "[X]" if task["done"] else "[ ]"
        print(f"{idx}. {status} {task['title']} (Tag: {task['tag']})")


def mark_done(tasks):
    """Marks a specific task as completed."""
    view_tasks(tasks)
    try:
        choice = int(input("\nEnter the number of the task to mark as done: "))
        tasks[choice - 1]["done"] = True
        save_tasks(tasks)
        print("Task updated!")
    except (ValueError, IndexError):
        print("Invalid selection. Please enter a valid task number.")


def delete_task(tasks):
    """Removes a task from the list."""
    view_tasks(tasks)
    try:
        choice = int(input("\nEnter the number of the task to delete: "))
        removed = tasks.pop(choice - 1)
        save_tasks(tasks)
        print(f"Deleted: {removed['title']}")
    except (ValueError, IndexError):
        print("Invalid selection.")


def main():
    """Main program loop and menu logic."""
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO MANAGER ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Select an option (1-5): ")

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            mark_done(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()