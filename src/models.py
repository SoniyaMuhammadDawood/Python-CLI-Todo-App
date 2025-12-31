from datetime import date
from typing import List, Optional
from .utils import is_overdue


class Task:
    def __init__(
        self,
        id: int,
        title: str,
        completed: bool = False,
        priority: str = "medium",
        tags: List[str] = None,
        due_date: date = None,
        recurrence: str = None
    ):
        self.id = id
        self.title = title
        self.completed = completed
        self.priority = priority if priority in ["high", "medium", "low"] else "medium"
        self.tags = tags if tags is not None else []
        self.due_date = due_date
        self.recurrence = recurrence  # None, "daily", "weekly", "monthly"

    def __str__(self) -> str:
        status_indicator = "✔" if self.completed else "✘"
        priority_indicator = f"[{self.priority.upper()}]" if self.priority != "medium" else ""
        overdue_indicator = "[OVERDUE]" if is_overdue(self.due_date, self.completed) else ""
        recurrence_indicator = "[RECURRING]" if self.recurrence else ""

        # Build the string with indicators
        indicators = " ".join(filter(None, [priority_indicator, overdue_indicator, recurrence_indicator]))
        if indicators:
            return f"[{self.id}] {self.title} [{status_indicator}] ({indicators})"
        else:
            return f"[{self.id}] {self.title} [{status_indicator}]"