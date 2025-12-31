"""Data models for the todo application."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique task identifier (auto-generated).
        title: Task title (required, non-empty).
        description: Task description (optional).
        priority: Task priority level (high/medium/low, default: medium).
        is_complete: Completion status (default: False).
    """

    id: int
    title: str
    description: str = ""
    priority: str = "medium"
    is_complete: bool = False

    def toggle_complete(self) -> None:
        """Toggle the task completion status between complete and incomplete."""
        self.is_complete = not self.is_complete

    def __str__(self) -> str:
        """Return formatted string representation for display.

        Returns:
            Formatted string with ID, priority, status, title, and description.
        """
        status = "[x]" if self.is_complete else "[ ]"

        # Priority indicator
        priority_map = {"high": "[H]", "medium": "[M]", "low": "[L]"}
        priority_display = priority_map.get(self.priority.lower(), "[M]")

        # Truncate title if too long (max 25 chars)
        title_display = self.title[:22] + "..." if len(self.title) > 25 else self.title

        # Truncate description if too long (max 30 chars)
        desc_display = self.description[:27] + "..." if len(self.description) > 30 else self.description

        return f"{self.id:<4} {priority_display:<8} {status:<8} {title_display:<25} {desc_display:<30}"
