# Todo CLI - Phase I: In-Memory Python CLI Todo Application

Part of "The Evolution of Todo" Project

A feature-rich command-line interface (CLI) to-do application built with Python. This application allows users to manage tasks efficiently through an intuitive menu-driven interface with advanced organizational features.

## Purpose and Real-World Use Case

The CLI To-Do Application is designed for users who prefer terminal-based productivity tools and need a simple yet powerful way to manage their tasks. It's ideal for developers, system administrators, and anyone who spends significant time in the terminal and wants to keep track of their tasks without leaving the command line.

The application provides all essential task management features with additional advanced capabilities like priorities, tags, search, filtering, and recurring tasks, making it suitable for both personal and professional task management.

## Features

### Core Features
- **Add Tasks**: Create new tasks with titles, priorities, tags, due dates, and recurrence options
- **View Tasks**: Display all tasks with visual indicators for status, priority, overdue status, and recurrence
- **Update Tasks**: Modify existing task details by ID
- **Delete Tasks**: Remove tasks with confirmation to prevent accidental deletion
- **Complete/Incomplete**: Toggle task completion status with automatic rescheduling for recurring tasks

### Advanced Features
- **Search Tasks**: Find tasks by keyword in titles (case-insensitive)
- **Filter Tasks**: Filter by status (completed/pending), priority (high/medium/low), or tags
- **Sort Tasks**: Sort by priority, title (alphabetically), or due date (nearest first)
- **Task Priorities**: Assign high, medium, or low priority to tasks (default: medium)
- **Task Tags**: Add multiple tags to categorize tasks
- **Due Dates**: Set optional due dates with validation and overdue indicators
- **Recurring Tasks**: Create daily, weekly, or monthly recurring tasks that automatically reschedule when completed

## CLI Menu Flow and User Interaction

```
========================================
CLI To-Do Application
========================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Search Tasks
7. Filter Tasks
8. Sort Tasks
9. Exit
========================================
Enter your choice (1-9): 1

--- Add New Task ---
Enter task title: fruits
Enter priority (high/medium/low) [default: medium]: high
Enter tags (comma-separated, optional): kiwi, banana, oranges
Enter due date (YYYY-MM-DD, optional): 2025-12-31
Enter recurrence (daily/weekly/monthly/none) [default: none]: daily
Task added successfully with ID 1!
```

## Folder Structure

```
spec/
├── .gitignore
├── CONSTITUTION.md
├── pyproject.toml
├── QWEN.md
├── README.md
├── uv
├── uv.lock
├── .git/
├── .qwen/
├── .specify/
├── .venv/
├── specs/
└── src/
    ├── cli.py          # CLI interface and menu handling
    ├── main.py         # Application entry point
    ├── manager.py      # Task management logic
    ├── models.py       # Task data model
    └── utils.py        # Utility functions (date validation, etc.)
```

The `src` directory contains all the application code:
- `main.py`: Entry point that initializes the application
- `cli.py`: Handles the command-line interface and user interactions
- `manager.py`: Core business logic for task management
- `models.py`: Defines the Task data structure
- `utils.py`: Helper functions for date validation and other utilities

## Installation

This application requires Python 3.13+ and uses UV for environment management.

1. Clone or download the repository
2. Install UV if you don't have it:
   ```bash
   pip install uv
   ```
3. Navigate to the project directory:
   ```bash
   cd CLI-To-Do-Application
   ```
4. Install dependencies:
   ```bash
   uv sync
   ```

## Running the Application

### From Project Root
```bash
uv run src.main:main
```

### From Inside src Directory
```bash
cd src
uv run main.py
```

## Example Usage Commands

```bash
# Run the application
uv run src.main:main

# Alternative run command
cd src && python main.py
```

## Dependencies and Libraries

- **Python 3.13+**: The application requires Python 3.13 or higher
- **prompt_toolkit>=3.0.0**: For enhanced CLI interactions (though not currently used in the codebase)
- **Standard Library**: Uses built-in Python modules for date handling and utilities

## Notes on Extensibility and Future Enhancements

The application is designed with clean architecture principles, making it easy to extend with additional features:

- **Storage**: Currently stores tasks in memory; could be extended to support file-based or database storage
- **UI**: Could be enhanced with a more sophisticated CLI interface using libraries like `prompt_toolkit`
- **Scheduling**: The recurring task system could be expanded with more complex recurrence patterns
- **Export/Import**: Could add functionality to export tasks to various formats (JSON, CSV)
- **Notifications**: Could implement time-based notifications for upcoming due dates
- **Categories**: Could expand the tagging system to support hierarchical categories

The modular design separates concerns between the CLI interface, task management logic, and data models, making it straightforward to add new features while maintaining existing functionality.