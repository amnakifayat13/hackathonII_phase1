# API Contracts: In-Memory Todo Console Application

## Command Interface Specifications

### Add Command
```
Command: python main.py add --title <title> [--description <description>]
```

**Input Parameters**:
- `title` (str, required): Title of the new task (1-200 characters)
- `description` (str, optional): Description of the new task (0-500 characters)

**Output**:
- Success: "Task added successfully with ID: {task_id}"
- Error: "Error: {error_message}"

**Validation**:
- Title must be non-empty
- Title must be 200 characters or less
- Description must be 500 characters or less if provided

### List Command
```
Command: python main.py list
```

**Input Parameters**: None

**Output**:
- Success: Formatted table of all tasks with ID, Title, Status, and Creation Date
- Error: "Error: {error_message}"

**Validation**: None required

### Complete Command
```
Command: python main.py complete --id <task_id>
```

**Input Parameters**:
- `task_id` (str, required): ID of the task to mark as completed

**Output**:
- Success: "Task {task_id} marked as completed"
- Error: "Error: {error_message}"

**Validation**:
- Task ID must exist in the task collection
- Task must be in "pending" status

### Delete Command
```
Command: python main.py delete --id <task_id>
```

**Input Parameters**:
- `task_id` (str, required): ID of the task to delete

**Output**:
- Success: "Task {task_id} deleted successfully"
- Error: "Error: {error_message}"

**Validation**:
- Task ID must exist in the task collection

## Error Handling

### Common Error Responses
- `TASK_NOT_FOUND`: "Error: Task with ID {task_id} not found"
- `INVALID_INPUT`: "Error: Invalid input - {details}"
- `TASK_COMPLETED`: "Error: Task is already completed"
- `GENERAL_ERROR`: "Error: An unexpected error occurred"

### Validation Error Responses
- `TITLE_REQUIRED`: "Error: Title is required for new tasks"
- `TITLE_TOO_LONG`: "Error: Title must be 200 characters or less"
- `DESCRIPTION_TOO_LONG`: "Error: Description must be 500 characters or less"

## Agent Interface Contracts

### Task State Manager Interface
```python
class TaskStateManager:
    def add_task(self, title: str, description: str = "") -> str:
        """Add a new task and return its ID"""

    def get_all_tasks(self) -> List[TodoTask]:
        """Return all tasks in the collection"""

    def update_task_status(self, task_id: str, status: str) -> bool:
        """Update a task's status, return success status"""

    def delete_task(self, task_id: str) -> bool:
        """Delete a task, return success status"""
```

### Validation Enforcer Interface
```python
class ValidationEnforcer:
    def validate_task_title(self, title: str) -> Tuple[bool, str]:
        """Validate task title, return (is_valid, error_message)"""

    def validate_task_description(self, description: str) -> Tuple[bool, str]:
        """Validate task description, return (is_valid, error_message)"""

    def validate_task_id(self, task_id: str, existing_ids: List[str]) -> Tuple[bool, str]:
        """Validate task ID exists, return (is_valid, error_message)"""

    def validate_task_status(self, status: str) -> Tuple[bool, str]:
        """Validate task status, return (is_valid, error_message)"""
```

### Console Interaction Handler Interface
```python
class ConsoleInteractionHandler:
    def handle_add_command(self, title: str, description: str = "") -> str:
        """Handle add command and return response string"""

    def handle_list_command(self) -> str:
        """Handle list command and return response string"""

    def handle_complete_command(self, task_id: str) -> str:
        """Handle complete command and return response string"""

    def handle_delete_command(self, task_id: str) -> str:
        """Handle delete command and return response string"""
```