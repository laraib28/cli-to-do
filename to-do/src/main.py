"""CLI interface for the todo application."""

import sys
from src.todo_service import TodoService


def display_menu() -> None:
    """Display the main menu with available options."""
    print("\n=== Todo Application ===")
    print("1. Add new task")
    print("2. List all tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Toggle complete/incomplete")
    print("0. Exit")
    print()


def handle_add(service: TodoService) -> None:
    """Handle adding a new task.

    Args:
        service: The TodoService instance.
    """
    print()
    while True:
        title = input("Title: ").strip()
        if not title:
            print("✗ Error: Title cannot be empty. Please enter a title.")
            continue
        break

    description = input("Description (optional): ").strip()

    # Prompt for priority with validation
    while True:
        priority_input = input("Priority (high/medium/low, default: medium): ").strip()
        if not priority_input:
            priority = "medium"
            break
        try:
            # Import validate_priority for validation
            from src.todo_service import validate_priority
            priority = validate_priority(priority_input)
            break
        except ValueError as e:
            print(f"✗ Error: {e}")
            continue

    try:
        task = service.add_task(title, description, priority)
        print(f"✓ Task {task.id} added successfully!")
    except ValueError as e:
        print(f"✗ Error: {e}")


def handle_list(service: TodoService) -> None:
    """Handle listing all tasks.

    Args:
        service: The TodoService instance.
    """
    print()
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks yet. Add a task to get started!")
        return

    # Display table header
    print("ID   Priority Status   Title                  Description")
    print("─" * 78)

    # Display each task using its __str__() method
    for task in tasks:
        print(task)


def handle_toggle(service: TodoService) -> None:
    """Handle toggling task completion status.

    Args:
        service: The TodoService instance.
    """
    print()
    try:
        task_id_input = input("Task ID: ").strip()
        task_id = int(task_id_input)

        # Get task to check current status
        task = service.get_task_by_id(task_id)
        if not task:
            print(f"✗ Error: Task ID {task_id} not found.")
            return

        # Toggle the task
        if service.toggle_complete(task_id):
            if task.is_complete:
                print(f"✓ Task {task_id} marked as COMPLETE.")
            else:
                print(f"✓ Task {task_id} marked as INCOMPLETE.")
        else:
            print(f"✗ Error: Task ID {task_id} not found.")

    except ValueError:
        print("✗ Error: Please enter a valid task ID (integer).")


def handle_delete(service: TodoService) -> None:
    """Handle deleting a task.

    Args:
        service: The TodoService instance.
    """
    print()
    try:
        task_id_input = input("Task ID: ").strip()
        task_id = int(task_id_input)

        if service.delete_task(task_id):
            print(f"✓ Task {task_id} deleted successfully!")
        else:
            print(f"✗ Error: Task ID {task_id} not found.")

    except ValueError:
        print("✗ Error: Please enter a valid task ID (integer).")


def handle_update(service: TodoService) -> None:
    """Handle updating a task's title and/or description.

    Args:
        service: The TodoService instance.
    """
    print()
    try:
        task_id_input = input("Task ID: ").strip()
        task_id = int(task_id_input)

        # Check if task exists
        task = service.get_task_by_id(task_id)
        if not task:
            print(f"✗ Error: Task ID {task_id} not found.")
            return

        # Get new title
        new_title_input = input("New title (press Enter to keep current): ").strip()
        new_title = new_title_input if new_title_input else None

        if new_title is not None and not new_title:
            print("✗ Error: Title cannot be empty.")
            return

        # Get new description
        new_description_input = input("New description (press Enter to keep current): ").strip()
        new_description = new_description_input if new_description_input else None

        # Get new priority with validation
        new_priority = None
        while True:
            new_priority_input = input("New priority (high/medium/low, press Enter to keep current): ").strip()
            if not new_priority_input:
                new_priority = None
                break
            try:
                from src.todo_service import validate_priority
                new_priority = validate_priority(new_priority_input)
                break
            except ValueError as e:
                print(f"✗ Error: {e}")
                continue

        # Update the task
        try:
            if service.update_task(task_id, new_title, new_description, new_priority):
                print(f"✓ Task {task_id} updated successfully!")
            else:
                print(f"✗ Error: Task ID {task_id} not found.")
        except ValueError as e:
            print(f"✗ Error: {e}")

    except ValueError:
        print("✗ Error: Please enter a valid task ID (integer).")


def main() -> None:
    """Main entry point for the CLI application.

    Creates a TodoService instance and runs an infinite loop presenting
    the menu and handling user choices until exit (choice 0).
    """
    service = TodoService()

    while True:
        display_menu()

        try:
            choice = input("Enter choice: ").strip()

            if choice == "0":
                print("Goodbye!")
                sys.exit(0)
            elif choice == "1":
                handle_add(service)
            elif choice == "2":
                handle_list(service)
            elif choice == "3":
                handle_update(service)
            elif choice == "4":
                handle_delete(service)
            elif choice == "5":
                handle_toggle(service)
            else:
                print("Invalid choice. Please enter a number from 0-5.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"✗ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
