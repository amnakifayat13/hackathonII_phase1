# Data Model: In-Memory Todo Console Application

## Entities

### TodoTask
Represents a single todo task in the application

**Fields**:
- `id`: str - Unique identifier for the task (UUID or auto-generated string)
- `title`: str - Title of the task (required, non-empty)
- `description`: str - Optional description of the task (can be empty)
- `status`: str - Current status of the task ("pending" or "completed")
- `created_at`: datetime - Timestamp when the task was created

**Validation Rules**:
- `title` must be a non-empty string (1-200 characters)
- `status` must be either "pending" or "completed"
- `id` must be unique across all tasks
- `created_at` must be a valid datetime object

**State Transitions**:
- "pending" → "completed" (via complete operation)
- No other state transitions are valid

### TaskCollection
Represents the collection of all tasks in memory

**Fields**:
- `tasks`: dict[str, TodoTask] - Dictionary mapping task IDs to TodoTask objects
- `next_id`: int - Counter for generating unique task IDs (if using numeric IDs)

**Validation Rules**:
- All task IDs in the collection must be unique
- No two tasks may have the same ID
- Maximum number of tasks is limited by available memory only

## Relationships

- TaskCollection contains multiple TodoTask instances
- Each TodoTask belongs to exactly one TaskCollection
- Task IDs are unique within the TaskCollection

## Data Lifecycle

### Creation
- A TodoTask is created with a unique ID, title, optional description, and "pending" status
- The created_at timestamp is set to the current time
- The task is added to the TaskCollection

### Update
- A TodoTask's status can be updated from "pending" to "completed"
- A TodoTask's title and description can be updated (optional feature)
- Updates happen in-place in the TaskCollection

### Deletion
- A TodoTask is removed from the TaskCollection
- The memory occupied by the task is freed when no other references exist
- Deletion is permanent and non-reversible (in-memory only)

## Constraints

- All data exists only in memory during runtime
- No persistence to external storage
- Data is destroyed when the application shuts down
- Task IDs must remain unique throughout the application lifecycle
- Task status values are restricted to "pending" and "completed"