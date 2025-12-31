from typing import Dict, List, Optional
from core.models.task import TodoTask


class TaskCollection:
    """
    Represents the collection of all tasks in memory

    Fields:
    - tasks: dict[str, TodoTask] - Dictionary mapping task IDs to TodoTask objects
    - next_id: int - Counter for generating unique task IDs (if using numeric IDs)
    """

    def __init__(self):
        """Initialize an empty task collection"""
        self.tasks: Dict[str, TodoTask] = {}
        self._next_id_counter = 1

    def add_task(self, task: TodoTask) -> bool:
        """
        Add a task to the collection

        Args:
            task: The task to add

        Returns:
            bool: True if the task was added successfully, False if ID already exists
        """
        if task.id in self.tasks:
            return False

        self.tasks[task.id] = task
        return True

    def get_task(self, task_id: str) -> Optional[TodoTask]:
        """
        Get a task by its ID

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Optional[TodoTask]: The task if found, None otherwise
        """
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Get all tasks in the collection

        Returns:
            List[TodoTask]: List of all tasks
        """
        return list(self.tasks.values())

    def update_task(self, task_id: str, **updates) -> bool:
        """
        Update a task's properties

        Args:
            task_id: The ID of the task to update
            **updates: The properties to update

        Returns:
            bool: True if the task was updated successfully, False if task not found
        """
        if task_id not in self.tasks:
            return False

        task = self.tasks[task_id]
        for key, value in updates.items():
            if hasattr(task, key):
                setattr(task, key, value)

        return True

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task from the collection

        Args:
            task_id: The ID of the task to delete

        Returns:
            bool: True if the task was deleted successfully, False if task not found
        """
        if task_id not in self.tasks:
            return False

        del self.tasks[task_id]
        return True

    def get_task_ids(self) -> List[str]:
        """
        Get all task IDs in the collection

        Returns:
            List[str]: List of all task IDs
        """
        return list(self.tasks.keys())

    def clear_all_tasks(self) -> None:
        """Clear all tasks from the collection"""
        self.tasks.clear()