# In-Memory Todo Console Application

A simple command-line application for managing todo tasks in memory. This application implements a three-agent architecture with clean separation of concerns.

## Features

- Add new todo tasks
- List all todo tasks
- Mark tasks as completed
- Delete tasks
- In-memory storage (no persistence)

## Prerequisites

- Python 3.11 or higher
- uv package manager

## Quickstart

1. **Clone the repository** (if applicable) or navigate to the project directory

2. **Set up the virtual environment**:
   ```bash
   uv venv
   source .venv/Scripts/activate  # On Windows
   # or
   source .venv/bin/activate     # On Linux/Mac
   ```

3. **Install dependencies**:
   ```bash
   uv init  # If starting a new project
   # or
   uv pip install -e .  # If using pyproject.toml
   ```

4. **Run the application**:
   ```bash
   python main.py --help
   ```

## Usage Examples

### Add a new task
```bash
python main.py add --title "Buy groceries" --description "Milk, bread, eggs"
```

### List all tasks
```bash
python main.py list
```

### Mark a task as completed
```bash
python main.py complete --id <task_id>
```

### Delete a task
```bash
python main.py delete --id <task_id>
```

## Architecture

The application follows a clean architecture pattern with three main agents:

1. **Task State Manager** (`services/task_state_manager.py`): Handles in-memory task state management
2. **Console Interaction Handler** (`cli/console_handler.py`): Manages console user interface
3. **Validation Enforcer** (`core/validation/enforcer.py`): Enforces input and command validation

## Project Structure

```
.
├── core/                   # Business logic and domain entities
│   ├── models/             # Data models
│   │   └── task.py         # TodoTask data class
│   └── validation/         # Validation logic
│       ├── task_validator.py   # Task validation functions
│       └── enforcer.py         # Validation enforcer class
├── services/               # In-memory state management
│   ├── task_storage.py     # Task collection storage
│   └── task_state_manager.py   # Task state management
├── cli/                    # Console interaction layer
│   ├── console_handler.py  # Console command handling
│   └── formatter.py        # Task formatting utilities
├── main.py                 # Application entry point
├── pyproject.toml          # Project dependencies and metadata
└── README.md               # This file
```

## Data Model

### TodoTask
- `id`: str - Unique identifier for the task
- `title`: str - Title of the task (required)
- `description`: str - Optional description of the task
- `status`: str - Task status ("pending" or "completed")
- `created_at`: datetime - Timestamp when task was created

## Error Handling

The application provides clear error messages for various failure scenarios:
- Invalid task titles or descriptions
- Non-existent task IDs
- Attempting to complete already completed tasks
- General system errors

## Limitations

- Data is stored only in memory and is lost when the application shuts down
- No authentication or authorization
- No data persistence to external storage