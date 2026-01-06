from typing import Optional, List
from ..models.todo import Todo
from .base import TodoRepository


class InMemoryTodoRepository(TodoRepository):
    """
    In-memory implementation of TodoRepository using a dictionary for O(1) lookups.
    """

    def __init__(self):
        self._todos = {}  # Dictionary to store todos with ID as key
        self._next_id = 1  # Auto-incrementing ID counter

    def create(self, todo: Todo) -> Todo:
        """Create a new todo task with auto-generated ID."""
        # Assign the next available ID to the todo
        todo.id = self._next_id
        self._todos[todo.id] = todo
        self._next_id += 1
        return todo

    def get(self, todo_id: int) -> Optional[Todo]:
        """Get a todo task by ID."""
        return self._todos.get(todo_id)

    def get_all(self) -> List[Todo]:
        """Get all todo tasks."""
        return list(self._todos.values())

    def update(self, todo_id: int, title: str = None, description: str = None, completed: bool = None) -> Optional[Todo]:
        """Update a todo task by ID."""
        if todo_id not in self._todos:
            return None

        todo = self._todos[todo_id]

        # Update fields if provided
        if title is not None:
            todo.title = title
        if description is not None:
            todo.description = description
        if completed is not None:
            todo.completed = completed

        return todo

    def delete(self, todo_id: int) -> bool:
        """Delete a todo task by ID."""
        if todo_id not in self._todos:
            return False

        del self._todos[todo_id]
        return True