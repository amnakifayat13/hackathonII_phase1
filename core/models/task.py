
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class TodoTask:
    """
    Represents a single todo task in the application

    Fields:
    - id: str - Unique identifier for the task (UUID or auto-generated string)
    - title: str - Title of the task (required, non-empty)
    - description: str - Optional description of the task (can be empty)
    - status: str - Current status of the task ("pending" or "completed")
    - created_at: datetime - Timestamp when the task was created
    """
    id: str
    title: str
    description: str = ""
    status: str = "pending"  # Either "pending" or "completed"
    created_at: datetime = None

    def __post_init__(self):
        """Initialize the created_at field if not provided"""
        if self.created_at is None:
            self.created_at = datetime.now()