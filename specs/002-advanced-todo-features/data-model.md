# Data Model: Advanced CLI To-Do Features

## Task Entity

### Fields
- **id**: int (required) - Unique identifier for the task
- **title**: str (required) - The task description/title
- **completed**: bool (required) - Whether the task is completed (default: False)
- **priority**: str (required) - Priority level (values: "high", "medium", "low"; default: "medium")
- **tags**: list[str] (optional) - List of tags associated with the task (default: empty list)
- **due_date**: date | None (optional) - Due date for the task (default: None)
- **recurrence**: str | None (optional) - Recurrence pattern (values: "daily", "weekly", "monthly", None; default: None)

### Validation Rules
- **id**: Must be a positive integer, auto-incremented
- **title**: Must be non-empty string after stripping whitespace
- **priority**: Must be one of "high", "medium", "low"; defaults to "medium" if not provided
- **tags**: Each tag must be a non-empty string; duplicates should be removed
- **due_date**: If provided, must be a valid date in the future or present
- **recurrence**: If provided, must be one of "daily", "weekly", "monthly"

### State Transitions
- **Created**: New task with default values
- **Updated**: Task properties modified (title, priority, tags, due_date)
- **Completed**: Task marked as completed
- **Rescheduled**: Recurring task completed and new instance created

## Priority Enum
- **Values**: "high", "medium", "low"
- **Default**: "medium"

## Recurrence Enum
- **Values**: "daily", "weekly", "monthly", None
- **Default**: None (not recurring)

## Relationships
- **Task to Tags**: One-to-many relationship (one task can have multiple tags)