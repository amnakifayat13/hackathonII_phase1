from typing import List, Optional
from core.models.task import TodoTask
from services.task_storage import TaskCollection
from uuid import uuid4


class TaskStateManager:
    """
    Agent 1: In-memory task state management
    Manages the state of all tasks in memory following clean architecture principles
    """

    def __init__(self):
        """Initialize the task state manager with an empty task collection"""
        self.task_collection = TaskCollection()

    def add_task(self, title: str, description: str = "") -> str:
        """
        Add a new task and return its ID

        Args:
            title: Title of the new task
            description: Description of the new task (optional)

        Returns:
            str: The ID of the newly created task
        """
        # Generate a unique ID for the task
        task_id = str(uuid4())

        # Create a new task with the generated ID
        new_task = TodoTask(
            id=task_id,
            title=title,
            description=description,
            status="pending"
        )

        # Add the task to the collection
        success = self.task_collection.add_task(new_task)

        if success:
            return task_id
        else:
            # This should not happen with UUIDs, but handle the edge case
            raise ValueError(f"Task with ID {task_id} already exists")

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Return all tasks in the collection

        Returns:
            List[TodoTask]: List of all tasks
        """
        return self.task_collection.get_all_tasks()

    def update_task_status(self, task_id: str, status: str) -> bool:
        """
        Update a task's status, return success status

        Args:
            task_id: ID of the task to update
            status: New status for the task ("pending" or "completed")

        Returns:
            bool: True if the update was successful, False otherwise
        """
        return self.task_collection.update_task(task_id, status=status)

    def update_task(self, task_id: str, title: str = None, description: str = None) -> bool:
        """
        Update a task's title and/or description, return success status

        Args:
            task_id: ID of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)

        Returns:
            bool: True if the update was successful, False otherwise
        """
        updates = {}
        if title is not None:
            updates['title'] = title
        if description is not None:
            updates['description'] = description

        if not updates:
            return True  # No updates needed, consider it successful

        return self.task_collection.update_task(task_id, **updates)

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task, return success status

        Args:
            task_id: ID of the task to delete

        Returns:
            bool: True if the deletion was successful, False otherwise
        """
        return self.task_collection.delete_task(task_id)

    def get_task(self, task_id: str) -> Optional[TodoTask]:
        """
        Get a specific task by ID

        Args:
            task_id: ID of the task to retrieve

        Returns:
            Optional[TodoTask]: The task if found, None otherwise
        """
        return self.task_collection.get_task(task_id)