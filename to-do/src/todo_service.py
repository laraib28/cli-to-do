"""Business logic for todo operations."""

from typing import List, Optional
from src.models import Task


def validate_priority(priority: str) -> str:
    """Validate and normalize priority value.

    Args:
        priority: Priority string (case-insensitive).

    Returns:
        Normalized priority ("high", "medium", or "low").

    Raises:
        ValueError: If priority is not valid.
    """
    normalized = priority.strip().lower()
    if normalized not in ["high", "medium", "low"]:
        raise ValueError(f"Invalid priority '{priority}'. Must be high, medium, or low.")
    return normalized


class TodoService:
    """Manages todo tasks with CRUD operations.

    This service handles all business logic for task management including:
    - Creating tasks with auto-incrementing IDs
    - Retrieving tasks (all or by ID)
    - No persistence - all data stored in-memory
    """

    def __init__(self) -> None:
        """Initialize the TodoService with empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "", priority: str = "medium") -> Task:
        """Create and add a new task.

        Args:
            title: Task title (must be non-empty).
            description: Optional task description (default: empty string).
            priority: Task priority (high/medium/low, default: medium).

        Returns:
            The newly created Task instance.

        Raises:
            ValueError: If title is empty after stripping whitespace or priority is invalid.
        """
        # Validate title is not empty
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        # Validate and normalize priority
        normalized_priority = validate_priority(priority)

        # Create new task with auto-incremented ID
        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip() if description else "",
            priority=normalized_priority,
            is_complete=False
        )

        # Add to list and increment ID counter
        self._tasks.append(task)
        self._next_id += 1

        return task

    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks.

        Returns:
            List of all Task instances (may be empty).
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Find a task by its ID.

        Args:
            task_id: The unique task identifier.

        Returns:
            The Task instance if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The unique task identifier.

        Returns:
            True if task was found and deleted, False otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def toggle_complete(self, task_id: int) -> bool:
        """Toggle a task's completion status.

        Args:
            task_id: The unique task identifier.

        Returns:
            True if task was found and toggled, False otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.toggle_complete()
            return True
        return False

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None, priority: Optional[str] = None) -> bool:
        """Update a task's title, description, and/or priority.

        Args:
            task_id: The unique task identifier.
            title: New title (if provided, must be non-empty).
            description: New description (if provided).
            priority: New priority (if provided, must be high/medium/low).

        Returns:
            True if task was found and updated, False otherwise.

        Raises:
            ValueError: If title is provided but empty, or priority is invalid.
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        # Update title if provided
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty")
            task.title = title.strip()

        # Update description if provided
        if description is not None:
            task.description = description.strip()

        # Update priority if provided
        if priority is not None:
            normalized_priority = validate_priority(priority)
            task.priority = normalized_priority

        return True
