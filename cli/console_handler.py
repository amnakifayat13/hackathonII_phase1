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
        self.task_state_manager = task_state_manager
        self.validation_enforcer = validation_enforcer

    # ---------------- ADD ----------------
    def handle_add_command(self, title: str, description: str = "") -> str:
        is_valid, errors = self.validation_enforcer.validate_new_task(title, description)
        if not is_valid:
            return f"Error: {'; '.join(errors)}"

        try:
            task_id = self.task_state_manager.add_task(title, description)
            return f"Task added successfully with ID: {task_id}"
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"

    # ---------------- LIST ----------------
    def handle_list_command(self) -> str:
        try:
            tasks = self.task_state_manager.get_all_tasks()
            return format_task_list(tasks)
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"

    # ---------------- COMPLETE ----------------
    def handle_complete_command(self, task_id: str) -> str:
        existing_ids = self.task_state_manager.task_collection.get_task_ids()
        is_valid, error_msg = self.validation_enforcer.validate_task_id(task_id, existing_ids)

        if not is_valid:
            return f"Error: {error_msg}"

        try:
            task = self.task_state_manager.get_task(task_id)
            if not task:
                return f"Error: Task with ID {task_id} not found"

            is_valid, error_msg = self.validation_enforcer.validate_task_status_transition(
                task.status, "completed"
            )
            if not is_valid:
                return f"Error: {error_msg}"

            self.task_state_manager.update_task_status(task_id, "completed")
            return f"Task {task_id} marked as completed"
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"

    # ---------------- UPDATE ✅ ----------------
    def handle_update_command(
        self,
        task_id: str,
        title: str | None = None,
        description: str | None = None
    ) -> str:
        existing_ids = self.task_state_manager.task_collection.get_task_ids()
        is_valid, error_msg = self.validation_enforcer.validate_task_id(task_id, existing_ids)

        if not is_valid:
            return f"Error: {error_msg}"

        if title is None and description is None:
            return "Error: Provide --title and/or --description to update"

        # Validate provided fields only
        if title is not None:
            is_valid, error_msg = self.validation_enforcer.validate_task_title(title)
            if not is_valid:
                return f"Error: {error_msg}"

        if description is not None:
            is_valid, error_msg = self.validation_enforcer.validate_task_description(description)
            if not is_valid:
                return f"Error: {error_msg}"

        try:
            self.task_state_manager.update_task(
                task_id=task_id,
                title=title,
                description=description
            )
            return f"Task {task_id} updated successfully"
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"

    # ---------------- DELETE ----------------
    def handle_delete_command(self, task_id: str) -> str:
        try:
            existing_ids = self.task_state_manager.task_collection.get_task_ids()
            if task_id not in existing_ids:
                return f"Error: Task with ID {task_id} not found"

            self.task_state_manager.delete_task(task_id)
            return f"Task {task_id} deleted successfully"
        except Exception as e:
            return f"Error: An unexpected error occurred - {str(e)}"
