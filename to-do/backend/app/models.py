"""SQLModel database models.

Task: T-522 - Reminder Scheduling Logic (Backend)
Added reminder_time and reminder_config fields to Task model.

Task: T-523 - Reminder Service (Worker)
Added Reminder model for reminders table.
"""

from sqlmodel import Field, SQLModel, Relationship
from sqlalchemy import Text, Column, text
from sqlalchemy.dialects.postgresql import JSONB, UUID as PostgreSQL_UUID
from datetime import datetime
from typing import Optional, Dict, Any, List
from uuid import UUID, uuid4


class User(SQLModel, table=True):
    """User model for authentication."""

    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True, max_length=255)
    hashed_password: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    tasks: list["Task"] = Relationship(back_populates="user")
    conversation_history: list["ConversationHistory"] = Relationship(back_populates="user")


class Task(SQLModel, table=True):
    """Task model for todo items.

    T-522: Added reminder_time and reminder_config fields.
    """

    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", index=True)
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="", max_length=2000)
    priority: str = Field(default="medium", max_length=10)
    is_complete: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # T-522: Phase V reminder fields (from migration 004)
    reminder_time: Optional[datetime] = Field(default=None)
    reminder_config: Optional[Dict[str, Any]] = Field(
        default=None,
        sa_column=Column(JSONB)
    )

    # Relationship
    user: Optional[User] = Relationship(back_populates="tasks")


class ConversationHistory(SQLModel, table=True):
    """Conversation history model for AI chat sessions."""

    __tablename__ = "conversation_history"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", index=True)
    role: str = Field(max_length=20)  # "user" or "assistant"
    content: str = Field(sa_column=Column(Text))
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)

    # Relationship
    user: Optional[User] = Relationship(back_populates="conversation_history")


class Reminder(SQLModel, table=True):
    """Reminder model for scheduled task reminders.

    Task: T-523 - Reminder Service (Worker)

    This model maps to the reminders table created in migration 004 (T-507).

    Note: Migration schema uses UUID types for id, task_id, and user_id.
    Current Task and User models use integer IDs. This mismatch will be
    resolved in a future Phase V migration that converts to UUIDs.

    For T-523, we use UUID types to match the migration schema.
    """

    __tablename__ = "reminders"

    id: UUID = Field(
        default_factory=uuid4,
        sa_column=Column(PostgreSQL_UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    )
    task_id: UUID = Field(
        sa_column=Column(PostgreSQL_UUID(as_uuid=True), nullable=False)
    )
    user_id: UUID = Field(
        sa_column=Column(PostgreSQL_UUID(as_uuid=True), nullable=False)
    )
    scheduled_time: datetime = Field(nullable=False)
    status: str = Field(default="pending", max_length=20)  # pending, fired, cancelled
    notification_channels: Dict[str, Any] = Field(
        default_factory=lambda: {"channels": ["email"]},
        sa_column=Column(JSONB, nullable=False)
    )
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    fired_at: Optional[datetime] = Field(default=None, nullable=True)
