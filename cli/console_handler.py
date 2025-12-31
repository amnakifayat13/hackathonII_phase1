from typing import TYPE_CHECKING
from core.validation.enforcer import ValidationEnforcer
from cli.formatter import format_task_list

if TYPE_CHECKING:
    from services.task_state_manager import TaskStateManager


class ConsoleInteractionHandler:
    """
    Agent 2: Console user interface
    Handles all console interactions and commands for the application
    """

    def __init__(self, task_state_manager: 'TaskStateManager', validation_enforcer: ValidationEnforcer):
        """
        Initialize the console interaction handler

        Args:
            task_state_manager: The task state manager agent
            validation_enforcer: The validation enforcer agent
        """
        self.task_state_manager = task_state_manager
        self.validation_enforcer = validation_enforcer

    def handle_add_command(self, title: str, description: str = "") -> str:
        """
        Handle add command and return response string

        Args:
            title: Title of the new task
            description: Description of the new task (optional)

        Returns:
            str: Response string to display to the user
        """
        # Validate the input first
        is_valid, errors = self.validation_enforcer.validate_new_task(title, description)

        if not is_valid:
            return f"Error: {'; '.join(errors)}"

        try:
            # Add the task through the task state manager
            task_id = self.task_state_manager.add_task(title, description)
            return f"Task added successfully with ID: {task_id}"
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"

    def handle_list_command(self) -> str:
        """
        Handle list command and return response string

        Returns:
            str: Response string to display to the user
        """
        try:
            tasks = self.task_state_manager.get_all_tasks()
            return format_task_list(tasks)
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"

    def handle_complete_command(self, task_id: str) -> str:
        """
        Handle complete command and return response string

        Args:
            task_id: ID of the task to mark as completed

        Returns:
            str: Response string to display to the user
        """
        # Validate the task ID exists
        existing_ids = self.task_state_manager.task_collection.get_task_ids()
        is_valid, error_msg = self.validation_enforcer.validate_task_id(task_id, existing_ids)

        if not is_valid:
            return f"Error: {error_msg}"

        try:
            # Get the current task to check its status
            task = self.task_state_manager.get_task(task_id)
            if not task:
                return f"Error: Task with ID {task_id} not found"

            # Validate the status transition
            is_valid, error_msg = self.validation_enforcer.validate_task_status_transition(task.status, "completed")
            if not is_valid:
                return f"Error: {error_msg}"

            # Update the task status
            success = self.task_state_manager.update_task_status(task_id, "completed")

            if success:
                return f"Task {task_id} marked as completed"
            else:
                return f"Error: Failed to update task status"
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"

    def handle_delete_command(self, task_id: str) -> str:
        """
        Handle delete command and return response string

        Args:
            task_id: ID of the task to delete

        Returns:
            str: Response string to display to the user
        """
        try:
            # Check if the task exists before attempting deletion
            existing_ids = self.task_state_manager.task_collection.get_task_ids()
            if task_id not in existing_ids:
                return f"Error: Task with ID {task_id} not found"

            # Delete the task
            success = self.task_state_manager.delete_task(task_id)

            if success:
                return f"Task {task_id} deleted successfully"
            else:
                return f"Error: Failed to delete task"
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"