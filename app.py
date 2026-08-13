"""A small command-line todo list with CSV persistence."""

from __future__ import annotations

import csv
from pathlib import Path


TODOS_FILE = Path("todos.csv")
todos: list[str] = []


def add_one_task(title):
    """Add a non-empty task title to the active list and return it."""
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title cannot be empty.")

    clean_title = title.strip()
    todos.append(clean_title)
    return clean_title


def print_list():
    """Print pending tasks with one-based positions and return the text."""
    if not todos:
        rendered = "No pending tasks."
    else:
        rendered = "\n".join(
            f"{position}. {title}"
            for position, title in enumerate(todos, start=1)
        )

    print(rendered)
    return rendered


def delete_task(number_to_delete):
    """Delete and return the task at a one-based list position."""
    try:
        position = int(number_to_delete)
    except (TypeError, ValueError) as error:
        raise ValueError("Task position must be a number.") from error

    if position < 1 or position > len(todos):
        raise ValueError("Task position is out of range.")

    return todos.pop(position - 1)


def save_todos():
    """Persist the active task list to ``todos.csv``."""
    with TODOS_FILE.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerows([title] for title in todos)
    return len(todos)


def load_todos():
    """Replace the active list with tasks read from ``todos.csv``."""
    todos.clear()
    if not TODOS_FILE.exists():
        return todos

    with TODOS_FILE.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        todos.extend(row[0].strip() for row in reader if row and row[0].strip())
    return todos


def _show_menu():
    print(
        "\nTodo List\n"
        "1. Add task\n"
        "2. List tasks\n"
        "3. Delete task\n"
        "4. Save tasks\n"
        "5. Load tasks\n"
        "6. Exit"
    )


def run_cli():
    """Run the interactive command-line interface."""
    load_todos()

    while True:
        _show_menu()
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                title = input("Task title: ")
                print(f"Added: {add_one_task(title)}")
            elif choice == "2":
                print_list()
            elif choice == "3":
                print_list()
                number = input("Task position to delete: ")
                print(f"Deleted: {delete_task(number)}")
            elif choice == "4":
                print(f"Saved {save_todos()} task(s) to {TODOS_FILE}.")
            elif choice == "5":
                print(f"Loaded {len(load_todos())} task(s) from {TODOS_FILE}.")
            elif choice == "6":
                print("Goodbye!")
                return
            else:
                print("Invalid option. Choose a number from 1 to 6.")
        except (OSError, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    run_cli()
