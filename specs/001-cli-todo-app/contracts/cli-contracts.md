# Component Interface Contract: CLI To-Do Application

## Task Model Contract

### Task Class Interface
```python
class Task:
    id: int          # Unique incremental identifier
    title: str       # Required task title
    description: str # Optional task description
    completed: bool  # Completion status (default: False)
    
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        # Creates a new task with specified properties
        pass
```

## Task Manager Contract

### TaskManager Class Interface
```python
class TaskManager:
    def add_task(self, title: str, description: str = "") -> Task:
        # Creates a new task with unique ID and adds to collection
        # Returns the created Task object
        # Raises ValueError if title is empty
        pass
    
    def get_all_tasks(self) -> List[Task]:
        # Returns all tasks in the collection
        pass
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        # Returns task with specified ID or None if not found
        pass
    
    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        # Updates task properties if task exists
        # Returns True if update successful, False otherwise
        pass
    
    def delete_task(self, task_id: int) -> bool:
        # Removes task from collection if it exists
        # Returns True if deletion successful, False otherwise
        pass
    
    def toggle_task_completion(self, task_id: int) -> bool:
        # Toggles completion status of task
        # Returns True if toggle successful, False otherwise
        pass
```

## CLI Interface Contract

### CLI Menu Options
The CLI must provide the following menu options:
- "Add Task" - Triggers task creation workflow
- "View Tasks" - Displays all tasks with status
- "Update Task" - Prompts for task ID and new values
- "Delete Task" - Prompts for task ID and confirms deletion
- "Mark Task Complete/Incomplete" - Prompts for task ID and toggles status
- "Exit" - Terminates the application

### Input Validation Requirements
- Task IDs must be positive integers that exist in the collection
- Task titles must not be empty or contain only whitespace
- User input must be validated before performing operations
- Error messages must be clear and actionable

### Display Requirements
- Tasks must be displayed with ID, title, description, and status
- Status must be visually distinguishable (e.g., ✔ for completed, ✘ for pending)
- Menu options must be clearly presented
- Confirmation prompts must be shown before destructive operations