# Quickstart Guide: Advanced CLI To-Do Features

## Prerequisites
- Python 3.13+
- UV package manager
- Windows, macOS, or Linux operating system

## Setup
1. Clone or navigate to the project directory
2. Ensure you're on the `002-advanced-todo-features` branch
3. Install dependencies: `uv sync` (or `uv run` to run directly)

## Running the Application
```bash
uv run python -m src.main
```

## New Features Overview

### 1. Enhanced Task Creation
When adding a task, you can now specify:
- Priority (high, medium, low)
- Tags (comma-separated list)
- Due date (YYYY-MM-DD format)
- Recurrence (daily, weekly, monthly)

### 2. Search Tasks
- Navigate to "Search Tasks" in the main menu
- Enter a keyword to search in task titles
- Case-insensitive matching

### 3. Filter Tasks
Filter tasks by:
- Completion status (completed/pending)
- Priority (high, medium, low)
- Tags (specific tag)

### 4. Sort Tasks
Sort tasks by:
- Priority (high to low)
- Title (alphabetically)
- Due date (nearest first)

### 5. Recurring Tasks
- Mark tasks as recurring when creating them
- When completed, recurring tasks automatically reschedule
- Choose from daily, weekly, or monthly recurrence

### 6. Overdue Task Indicators
- Tasks with past due dates are marked with [OVERDUE] indicator
- Visual distinction helps identify urgent tasks

## Example Usage
1. Add a high priority work task with due date:
   - Select "Add Task"
   - Enter title: "Prepare presentation"
   - Set priority: "high"
   - Add tags: "work,presentation"
   - Set due date: "2025-02-15"
   - Set recurrence: "none"

2. Search for tasks:
   - Select "Search Tasks"
   - Enter keyword: "presentation"
   - View matching results

3. Filter by priority:
   - Select "Filter Tasks"
   - Choose "Priority"
   - Select "high"
   - View only high priority tasks