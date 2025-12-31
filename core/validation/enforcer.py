from typing import Tuple, List
from core.validation.task_validator import (
    validate_task_title,
    validate_task_description,
    validate_task_status,
    validate_task_id,
    validate_task_status_transition
)


class ValidationEnforcer:
    """
    Agent 3: Input and command validation
    Enforces validation rules for all inputs and commands in the application
    """

    def __init__(self):
        """Initialize the validation enforcer"""
        pass

    def validate_task_title(self, title: str) -> Tuple[bool, str]:
        """
        Validate task title, return (is_valid, error_message)

        Args:
            title: The task title to validate

        Returns:
            Tuple[bool, str]: (is_valid, error_message)
        """
        return validate_task_title(title)

    def validate_task_description(self, description: str) -> Tuple[bool, str]:
        """
        Validate task description, return (is_valid, error_message)

        Args:
            description: The task description to validate

        Returns:
            Tuple[bool, str]: (is_valid, error_message)
        """
        return validate_task_description(description)

    def validate_task_id(self, task_id: str, existing_ids: List[str]) -> Tuple[bool, str]:
        """
        Validate task ID exists, return (is_valid, error_message)

        Args:
            task_id: The task ID to validate
            existing_ids: List of existing task IDs to check against

        Returns:
            Tuple[bool, str]: (is_valid, error_message)
        """
        return validate_task_id(task_id, existing_ids)

    def validate_task_status(self, status: str) -> Tuple[bool, str]:
        """
        Validate task status, return (is_valid, error_message)

        Args:
            status: The task status to validate

        Returns:
            Tuple[bool, str]: (is_valid, error_message)
        """
        return validate_task_status(status)

    def validate_new_task(self, title: str, description: str = "") -> Tuple[bool, List[str]]:
        """
        Validate all fields for a new task

        Args:
            title: The task title to validate
            description: The task description to validate

        Returns:
            Tuple[bool, List[str]]: (is_valid, list_of_error_messages)
        """
        errors = []

        # Validate title
        is_valid, error_msg = self.validate_task_title(title)
        if not is_valid:
            errors.append(error_msg)

        # Validate description
        is_valid, error_msg = self.validate_task_description(description)
        if not is_valid:
            errors.append(error_msg)

        return len(errors) == 0, errors

    def validate_task_update(self, title: str = None, description: str = None, status: str = None) -> Tuple[bool, List[str]]:
        """
        Validate fields for task updates

        Args:
            title: The task title to validate (if being updated)
            description: The task description to validate (if being updated)
            status: The task status to validate (if being updated)

        Returns:
            Tuple[bool, List[str]]: (is_valid, list_of_error_messages)
        """
        errors = []

        if title is not None:
            is_valid, error_msg = self.validate_task_title(title)
            if not is_valid:
                errors.append(error_msg)

        if description is not None:
            is_valid, error_msg = self.validate_task_description(description)
            if not is_valid:
                errors.append(error_msg)

        if status is not None:
            is_valid, error_msg = self.validate_task_status(status)
            if not is_valid:
                errors.append(error_msg)

        return len(errors) == 0, errors

    def validate_task_status_transition(self, current_status: str, new_status: str) -> Tuple[bool, str]:
        """
        Validate task status transitions, return (is_valid, error_message)

        Args:
            current_status: Current status of the task
            new_status: New status to transition to

        Returns:
            Tuple[bool, str]: (is_valid, error_message)
        """
        return validate_task_status_transition(current_status, new_status)