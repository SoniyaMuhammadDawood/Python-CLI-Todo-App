from typing import List, Optional
from datetime import date
from .models import Task
from .utils import validate_date_format, parse_date, is_overdue


class TaskManager:
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, priority: str = "medium", tags: List[str] = None, due_date_str: str = None, recurrence: str = None) -> Task:
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")

        # Validate priority
        if priority not in ["high", "medium", "low"]:
            priority = "medium"  # Default to medium if invalid

        # Process tags - remove duplicates and empty strings
        processed_tags = []
        if tags:
            for tag in tags:
                if tag and tag.strip() and tag.strip() not in processed_tags:
                    processed_tags.append(tag.strip())

        # Validate due date if provided
        due_date = None
        if due_date_str:
            if validate_date_format(due_date_str):
                due_date = parse_date(due_date_str)
            else:
                raise ValueError(f"Invalid date format: {due_date_str}. Expected YYYY-MM-DD.")

        # Validate recurrence if provided
        if recurrence and recurrence not in ["daily", "weekly", "monthly"]:
            recurrence = None  # Default to None if invalid

        task = Task(
            id=self._next_id,
            title=title.strip(),
            priority=priority,
            tags=processed_tags,
            due_date=due_date,
            recurrence=recurrence
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str = None, priority: str = None, tags: List[str] = None, due_date_str: str = None) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                if not title.strip():
                    raise ValueError("Task title cannot be empty or contain only whitespace")
                task.title = title.strip()

            if priority is not None:
                if priority in ["high", "medium", "low"]:
                    task.priority = priority

            if tags is not None:
                processed_tags = []
                for tag in tags:
                    if tag and tag.strip() and tag.strip() not in processed_tags:
                        processed_tags.append(tag.strip())
                task.tags = processed_tags

            if due_date_str is not None:
                if due_date_str.strip() == "":
                    task.due_date = None
                elif validate_date_format(due_date_str):
                    task.due_date = parse_date(due_date_str)
                else:
                    raise ValueError(f"Invalid date format: {due_date_str}. Expected YYYY-MM-DD.")

            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def toggle_task_completion(self, task_id: int) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            # If the task is recurring and we're marking it as complete,
            # create a new instance of the task
            if task.recurrence and not task.completed:
                # Mark the current task as completed and create a new one
                self.complete_and_reschedule(task_id)
            else:
                task.completed = not task.completed
            return True
        return False

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Find tasks containing the keyword in the title (case-insensitive).

        Args:
            keyword: Search term to look for in task titles

        Returns:
            List of Task objects that match the search term
        """
        if not keyword:
            return []

        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in self._tasks:
            if keyword_lower in task.title.lower():
                matching_tasks.append(task)

        return matching_tasks

    def filter_tasks(self, status: bool = None, priority: str = None, tag: str = None) -> List[Task]:
        """
        Filter tasks by various criteria.

        Args:
            status: Completion status (True for completed, False for pending, None for any)
            priority: Priority level ("high", "medium", "low", None for any)
            tag: Specific tag to filter by (None for any)

        Returns:
            List of Task objects that match all specified criteria
        """
        filtered_tasks = []

        for task in self._tasks:
            # Check status if specified
            if status is not None and task.completed != status:
                continue

            # Check priority if specified
            if priority is not None and task.priority != priority:
                continue

            # Check tag if specified
            if tag is not None and tag not in task.tags:
                continue

            filtered_tasks.append(task)

        return filtered_tasks

    def sort_tasks(self, by: str) -> List[Task]:
        """
        Sort tasks by specified criteria.

        Args:
            by: Sort criteria ("priority", "title", "due_date")

        Returns:
            List of Task objects sorted by the specified criteria
        """
        if by == "priority":
            # Sort by priority: high, medium, low
            priority_order = {"high": 0, "medium": 1, "low": 2}
            return sorted(self._tasks, key=lambda task: priority_order.get(task.priority, 3))
        elif by == "title":
            # Sort alphabetically by title
            return sorted(self._tasks, key=lambda task: task.title.lower())
        elif by == "due_date":
            # Sort by due date, with None dates at the end
            def sort_key(task):
                if task.due_date is None:
                    # Return a date far in the future to put None dates at the end
                    return date.max
                return task.due_date
            return sorted(self._tasks, key=sort_key)
        else:
            # If invalid sort criteria, return unsorted list
            return self._tasks.copy()

    def get_overdue_tasks(self) -> List[Task]:
        """
        Get all tasks with past due dates that are not completed.

        Returns:
            List of Task objects that are overdue
        """
        overdue_tasks = []
        for task in self._tasks:
            if is_overdue(task.due_date, task.completed):
                overdue_tasks.append(task)
        return overdue_tasks

    def complete_and_reschedule(self, task_id: int) -> Optional[Task]:
        """
        Complete a recurring task and create a new instance based on recurrence pattern.

        Args:
            task_id: ID of the recurring task to complete

        Returns:
            New Task object if recurring, otherwise None
        """
        task = self.get_task_by_id(task_id)
        if not task or not task.recurrence:
            return None

        # Mark the current task as completed
        task.completed = True

        # Create a new task based on the recurrence pattern
        from datetime import timedelta
        new_due_date = None

        if task.due_date:
            if task.recurrence == "daily":
                new_due_date = task.due_date + timedelta(days=1)
            elif task.recurrence == "weekly":
                new_due_date = task.due_date + timedelta(weeks=1)
            elif task.recurrence == "monthly":
                # For monthly recurrence, we'll add 30 days for simplicity
                # A more sophisticated approach would handle month boundaries
                new_due_date = task.due_date + timedelta(days=30)

        # Create a new task with the same properties but a new ID and due date
        new_task = self.add_task(
            title=task.title,
            priority=task.priority,
            tags=task.tags,
            due_date_str=new_due_date.strftime('%Y-%m-%d') if new_due_date else None,
            recurrence=task.recurrence
        )
        return new_task