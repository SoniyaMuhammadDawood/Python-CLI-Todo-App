# Data Model: CLI To-Do Application

## Task Entity

### Fields
- **id**: Integer (required, unique incremental identifier)
- **title**: String (required, minimum 1 character)
- **description**: String (optional, can be empty)
- **completed**: Boolean (required, default: false)

### Validation Rules
- Title must not be empty or contain only whitespace
- ID must be unique within the session
- ID must be a positive integer
- Description can be empty but not null

### State Transitions
- **Pending → Completed**: When user marks task as complete
- **Completed → Pending**: When user marks task as incomplete

## TaskManager (Collection)

### Responsibilities
- Maintain in-memory list of Task entities
- Generate unique incremental IDs for new tasks
- Provide methods for CRUD operations on tasks
- Validate task data before operations

### Constraints
- All data exists only in memory during session
- Data is lost when application closes
- Maximum recommended tasks: 100 (for performance)