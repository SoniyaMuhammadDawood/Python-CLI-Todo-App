from .manager import TaskManager
from .cli import TodoCLI

def main():
    task_manager = TaskManager()
    cli = TodoCLI(task_manager)
    cli.run()

if __name__ == "__main__":
    main()
