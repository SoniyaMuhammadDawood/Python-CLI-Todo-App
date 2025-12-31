# Task API Contract: Advanced CLI To-Do Features

## Overview
This document defines the API contracts for the enhanced task management functionality in the CLI To-Do application.

## Task Creation
### Endpoint: `TaskManager.add_task(title, priority, tags, due_date, recurrence)`
- **Purpose**: Create a new task with advanced properties
- **Parameters**:
  - `title` (str, required): Task title
  - `priority` (str, optional): Priority level ("high", "medium", "low"; default: "medium")
  - `tags` (list[str], optional): List of tags (default: [])
  - `due_date` (date, optional): Due date (default: None)
  - `recurrence` (str, optional): Recurrence pattern ("daily", "weekly", "monthly", None; default: None)
- **Returns**: Task object
- **Errors**: ValueError if validation fails

## Task Search
### Endpoint: `TaskManager.search_tasks(keyword)`
- **Purpose**: Find tasks containing the keyword in the title
- **Parameters**:
  - `keyword` (str, required): Search term
- **Returns**: List of Task objects
- **Behavior**: Case-insensitive substring matching

## Task Filter
### Endpoint: `TaskManager.filter_tasks(status, priority, tag)`
- **Purpose**: Filter tasks by various criteria
- **Parameters**:
  - `status` (bool, optional): Completion status (True for completed, False for pending)
  - `priority` (str, optional): Priority level ("high", "medium", "low")
  - `tag` (str, optional): Specific tag to filter by
- **Returns**: List of Task objects
- **Behavior**: Returns tasks matching ALL specified criteria

## Task Sort
### Endpoint: `TaskManager.sort_tasks(by)`
- **Purpose**: Sort tasks by specified criteria
- **Parameters**:
  - `by` (str, required): Sort criteria ("priority", "title", "due_date")
- **Returns**: List of Task objects
- **Behavior**: 
  - "priority": High, Medium, Low
  - "title": Alphabetical order
  - "due_date": Nearest due dates first

## Recurring Task Rescheduling
### Endpoint: `TaskManager.complete_and_reschedule(task_id)`
- **Purpose**: Complete a recurring task and create a new instance
- **Parameters**:
  - `task_id` (int, required): ID of the recurring task to complete
- **Returns**: New Task object if recurring, otherwise None
- **Behavior**: Creates new instance based on recurrence pattern

## Overdue Task Detection
### Endpoint: `TaskManager.get_overdue_tasks()`
- **Purpose**: Get all tasks with past due dates that are not completed
- **Returns**: List of Task objects
- **Behavior**: Only returns incomplete tasks with due dates in the past