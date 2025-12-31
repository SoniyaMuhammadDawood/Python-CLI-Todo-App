from typing import Optional
from .manager import TaskManager
from .models import Task

class TodoCLI:
    def __init__(self, task_manager: TaskManager):
        self.task_manager = task_manager
        self.running = True

    def run(self):
        while self.running:
            self.display_menu()
            choice = self.get_user_choice()
            self.handle_choice(choice)

    def display_menu(self):
        print("\n" + "="*40)
        print("CLI To-Do Application")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Search Tasks")
        print("7. Filter Tasks")
        print("8. Sort Tasks")
        print("9. Exit")
        print("="*40)

    def get_user_choice(self):
        try:
            choice = input("Enter your choice (1-9): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            self.running = False
            return "9"

    def handle_choice(self, choice: str):
        if choice == "1":
            self.add_task()
        elif choice == "2":
            self.view_tasks()
        elif choice == "3":
            self.update_task()
        elif choice == "4":
            self.delete_task()
        elif choice == "5":
            self.toggle_task_completion()
        elif choice == "6":
            self.search_tasks()
        elif choice == "7":
            self.filter_tasks()
        elif choice == "8":
            self.sort_tasks()
        elif choice == "9":
            self.exit_app()
        else:
            print("Invalid choice. Please enter a number between 1 and 9.")

    def add_task(self):
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()
        if not title:
            print("Task title cannot be empty!")
            return

        # Get priority
        priority = input("Enter priority (high/medium/low) [default: medium]: ").strip().lower()
        if priority not in ["high", "medium", "low"]:
            priority = "medium"

        # Get tags
        tags_input = input("Enter tags (comma-separated, optional): ").strip()
        tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else []

        # Get due date
        due_date = input("Enter due date (YYYY-MM-DD, optional): ").strip()
        if due_date == "":
            due_date = None

        # Get recurrence
        recurrence = input("Enter recurrence (daily/weekly/monthly/none) [default: none]: ").strip().lower()
        if recurrence not in ["daily", "weekly", "monthly"]:
            recurrence = None

        try:
            task = self.task_manager.add_task(title, priority, tags, due_date, recurrence)
            print(f"Task added successfully with ID {task.id}!")
        except ValueError as e:
            print(f"Error: {e}")

    def view_tasks(self):
        print("\n--- All Tasks ---")
        tasks = self.task_manager.get_all_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                print(task)

    def update_task(self):
        print("\n--- Update Task ---")
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return
        if not self.task_manager.get_task_by_id(task_id):
            print(f"No task found with ID {task_id}")
            return
        title = input("Enter new title (leave blank to keep current): ").strip()
        update_title = title if title else None
        try:
            if self.task_manager.update_task(task_id, update_title):
                print("Task updated successfully!")
            else:
                print("Failed to update task.")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task(self):
        print("\n--- Delete Task ---")
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return
        if not self.task_manager.get_task_by_id(task_id):
            print(f"No task found with ID {task_id}")
            return
        confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ").lower()
        if confirm in ['y', 'yes']:
            if self.task_manager.delete_task(task_id):
                print("Task deleted successfully!")
            else:
                print("Failed to delete task.")
        else:
            print("Task deletion cancelled.")

    def toggle_task_completion(self):
        print("\n--- Toggle Task Completion ---")
        try:
            task_id = int(input("Enter task ID to toggle: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return
        if not self.task_manager.get_task_by_id(task_id):
            print(f"No task found with ID {task_id}")
            return
        if self.task_manager.toggle_task_completion(task_id):
            task = self.task_manager.get_task_by_id(task_id)
            status = "completed" if task.completed else "pending"
            print(f"Task {task_id} marked as {status}!")
        else:
            print("Failed to toggle task completion.")

    def exit_app(self):
        print("Goodbye!")
        self.running = False

    def search_tasks(self):
        print("\n--- Search Tasks ---")
        keyword = input("Enter keyword to search for: ").strip()
        if not keyword:
            print("Keyword cannot be empty!")
            return

        matching_tasks = self.task_manager.search_tasks(keyword)
        if not matching_tasks:
            print("No tasks found matching your search.")
        else:
            print(f"\n--- Found {len(matching_tasks)} task(s) ---")
            for task in matching_tasks:
                print(task)

    def filter_tasks(self):
        print("\n--- Filter Tasks ---")
        print("Filter by:")
        print("1. Status (completed/pending)")
        print("2. Priority (high/medium/low)")
        print("3. Tag")
        print("4. All of the above")

        try:
            filter_choice = input("Enter your choice (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nReturning to main menu...")
            return

        status = None
        priority = None
        tag = None

        if filter_choice == "1":
            status_input = input("Show completed tasks? (y/n): ").strip().lower()
            status = status_input in ['y', 'yes']
        elif filter_choice == "2":
            priority_input = input("Enter priority (high/medium/low): ").strip().lower()
            if priority_input in ["high", "medium", "low"]:
                priority = priority_input
            else:
                print("Invalid priority. Using all priorities.")
        elif filter_choice == "3":
            tag = input("Enter tag to filter by: ").strip()
            if not tag:
                print("Tag cannot be empty!")
                return
        elif filter_choice == "4":
            status_input = input("Show completed tasks? (y/n): ").strip().lower()
            status = status_input in ['y', 'yes']

            priority_input = input("Enter priority (high/medium/low, optional): ").strip().lower()
            if priority_input in ["high", "medium", "low"]:
                priority = priority_input

            tag_input = input("Enter tag to filter by (optional): ").strip()
            if tag_input:
                tag = tag_input
        else:
            print("Invalid choice. Showing all tasks.")
            return

        filtered_tasks = self.task_manager.filter_tasks(status=status, priority=priority, tag=tag)
        if not filtered_tasks:
            print("No tasks found matching your filters.")
        else:
            print(f"\n--- Found {len(filtered_tasks)} task(s) ---")
            for task in filtered_tasks:
                print(task)

    def sort_tasks(self):
        print("\n--- Sort Tasks ---")
        print("Sort by:")
        print("1. Priority (high to low)")
        print("2. Title (alphabetically)")
        print("3. Due date (nearest first)")

        try:
            sort_choice = input("Enter your choice (1-3): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nReturning to main menu...")
            return

        sort_by = None
        if sort_choice == "1":
            sort_by = "priority"
        elif sort_choice == "2":
            sort_by = "title"
        elif sort_choice == "3":
            sort_by = "due_date"
        else:
            print("Invalid choice. Using default sorting.")
            return

        sorted_tasks = self.task_manager.sort_tasks(sort_by)
        if not sorted_tasks:
            print("No tasks to sort.")
        else:
            print(f"\n--- Sorted {len(sorted_tasks)} task(s) by {sort_by} ---")
            for task in sorted_tasks:
                print(task)
