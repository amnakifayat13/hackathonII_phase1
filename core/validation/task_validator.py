from typing import Tuple
from datetime import datetime


def validate_task_title(title: str) -> Tuple[bool, str]:
    """
    Validates the task title according to the following rules:
    - Must be a non-empty string
    - Must be 200 characters or less

    Args:
        title: The task title to validate

    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    if not title or not isinstance(title, str):
        return False, "Title is required for new tasks"

    if len(title) == 0:
        return False, "Title is required for new tasks"

    if len(title) > 200:
        return False, "Title must be 200 characters or less"

    return True, ""


def validate_task_description(description: str) -> Tuple[bool, str]:
    """
    Validates the task description according to the following rules:
    - Must be 500 characters or less if provided

    Args:
        description: The task description to validate

    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    if description and len(description) > 500:
        return False, "Description must be 500 characters or less"

    return True, ""


def validate_task_status(status: str) -> Tuple[bool, str]:
    """
    Validates the task status according to the following rules:
    - Must be either "pending" or "completed"

    Args:
        status: The task status to validate

    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    if status not in ["pending", "completed"]:
        return False, f"Invalid status: {status}. Status must be 'pending' or 'completed'"

    return True, ""


def validate_task_id(task_id: str, existing_ids: list) -> Tuple[bool, str]:
    """
    Validates the task ID according to the following rules:
    - Must exist in the existing IDs list

    Args:
        task_id: The task ID to validate
        existing_ids: List of existing task IDs to check against

    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    if not task_id:
        return False, "Task ID is required"

    if task_id not in existing_ids:
        return False, f"Task with ID {task_id} not found"

    return True, ""


def validate_datetime(dt: datetime) -> Tuple[bool, str]:
    """
    Validates that the provided value is a valid datetime object

    Args:
        dt: The datetime object to validate

    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    if not isinstance(dt, datetime):
        return False, "Invalid datetime object"

    return True, ""


def validate_task_status_transition(current_status: str, new_status: str) -> Tuple[bool, str]:
    """
    Validates task status transitions according to the following rules:
    - "pending" → "completed" is allowed
    - No other transitions are valid

    Args:
        current_status: Current status of the task
        new_status: New status to transition to

    Returns:
        Tuple[bool, str]: (is_valid, error_message)
    """
    if current_status == "completed" and new_status == "completed":
        return False, "Task is already completed"

    if current_status == "completed" and new_status == "pending":
        return False, "Cannot revert completed task to pending status"

    if current_status == "pending" and new_status == "completed":
        return True, ""

    if current_status == "pending" and new_status == "pending":
        return True, ""  # No change, but not an error

    return False, f"Invalid status transition from {current_status} to {new_status}"