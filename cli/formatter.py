from typing import List
from core.models.task import TodoTask


def format_task_list(tasks: List[TodoTask]) -> str:
    """
    Format a list of tasks in a readable format

    Args:
        tasks: List of TodoTask objects to format

    Returns:
        str: Formatted string representation of the tasks
    """
    if not tasks:
        return "No tasks found."

    # Create a formatted table
    result = []
    result.append(f"{'ID':<36} {'Status':<10} {'Title':<30} {'Description'}")
    result.append("-" * 90)

    for task in tasks:
        status = task.status
        title = task.title[:27] + "..." if len(task.title) > 30 else task.title
        description = task.description[:30] + "..." if len(task.description) > 30 else task.description
        result.append(f"{task.id:<36} {status:<10} {title:<30} {description}")

    return "\n".join(result)


def format_single_task(task: TodoTask) -> str:
    """
    Format a single task in a readable format

    Args:
        task: TodoTask object to format

    Returns:
        str: Formatted string representation of the task
    """
    return f"ID: {task.id}\nTitle: {task.title}\nDescription: {task.description}\nStatus: {task.status}\nCreated: {task.created_at}"