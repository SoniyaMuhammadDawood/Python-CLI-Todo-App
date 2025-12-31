"""Utility functions for the CLI To-Do application."""
from datetime import datetime, date
from typing import Union


def validate_date_format(date_str: str) -> bool:
    """
    Validate if the given string is in YYYY-MM-DD format and represents a valid date.
    
    Args:
        date_str: Date string to validate
        
    Returns:
        True if the date string is valid, False otherwise
    """
    if not date_str or not isinstance(date_str, str):
        return False
    
    try:
        # This will raise ValueError if the format is incorrect or date is invalid
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def parse_date(date_str: str) -> Union[date, None]:
    """
    Parse a date string in YYYY-MM-DD format to a date object.
    
    Args:
        date_str: Date string in YYYY-MM-DD format
        
    Returns:
        Date object if parsing is successful, None otherwise
    """
    if not date_str or not isinstance(date_str, str):
        return None
    
    try:
        return datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        return None


def is_overdue(due_date: date, completed: bool) -> bool:
    """
    Check if a task is overdue based on its due date and completion status.
    
    Args:
        due_date: The due date of the task
        completed: Whether the task is completed
        
    Returns:
        True if the task is overdue, False otherwise
    """
    if not due_date or completed:
        return False
    
    today = date.today()
    return due_date < today


def clear_screen():
    """Clear the terminal screen."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')