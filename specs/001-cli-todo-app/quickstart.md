# Quickstart Guide: CLI To-Do Application

## Prerequisites
- Python 3.13+
- UV package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync`
4. Run the application: `uv run python src/main.py`

## Usage
1. Run the application: `uv run python src/main.py`
2. Use arrow keys (↑ ↓) to navigate the menu
3. Press Enter to select an option
4. Follow the on-screen prompts for each operation

## Available Operations
- Add Task: Create a new task with title and optional description
- View Tasks: Display all tasks with their status
- Update Task: Modify title or description of an existing task
- Delete Task: Remove a task (with confirmation)
- Mark Task Complete/Incomplete: Toggle task completion status
- Exit: Close the application

## Development
- Source code is located in the `src/` directory
- Main entry point: `src/main.py`
- Task model: `src/models.py`
- Task management logic: `src/manager.py`
- CLI interface: `src/cli.py`
- Utilities: `src/utils.py`