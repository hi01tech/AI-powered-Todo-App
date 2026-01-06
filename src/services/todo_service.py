from typing import Optional, List
from ..models.todo import Todo
from ..repositories.todo_repository import InMemoryTodoRepository


class TodoService:
    """
    Service layer for todo operations that manages business logic and coordinates
    between the UI and repository layers.
    """

    def __init__(self, repository: InMemoryTodoRepository):
        self.repository = repository

    def add_task(self, title: str, description: str = None) -> Todo:
        """
        Add a new task with title and optional description.
        """
        # Validate required title field
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        # Create a new Todo instance
        todo = Todo(id=0, title=title.strip(), description=description, completed=False)

        # Save to repository (which will assign an ID)
        saved_todo = self.repository.create(todo)
        return saved_todo

    def get_all_tasks(self) -> List[Todo]:
        """
        Get all tasks, sorted by ID in ascending order.
        """
        tasks = self.repository.get_all()
        # Sort tasks by ID to ensure consistent display order
        return sorted(tasks, key=lambda task: task.id)

    def update_task(self, todo_id: int, title: str = None, description: str = None) -> Optional[Todo]:
        """
        Update task details (title and/or description) by ID.
        Preserves the original completion status unless explicitly changed.
        """
        # Get the existing task
        existing_todo = self.repository.get(todo_id)
        if existing_todo is None:
            return None

        # Update the task with provided values (or keep existing values)
        updated_todo = self.repository.update(
            todo_id,
            title=title if title is not None else existing_todo.title,
            description=description if description is not None else existing_todo.description
        )
        return updated_todo

    def delete_task(self, todo_id: int) -> bool:
        """
        Delete a task by ID.
        """
        return self.repository.delete(todo_id)

    def toggle_task_status(self, todo_id: int) -> Optional[Todo]:
        """
        Toggle the completion status of a task by ID.
        """
        # Get the existing task
        existing_todo = self.repository.get(todo_id)
        if existing_todo is None:
            return None

        # Toggle the completion status
        new_completed_status = not existing_todo.completed

        # Update the task with the toggled completion status
        updated_todo = self.repository.update(
            todo_id,
            completed=new_completed_status
        )
        return updated_todo