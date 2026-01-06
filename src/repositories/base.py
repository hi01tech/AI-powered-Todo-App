from typing import Optional, List
from ..models.todo import Todo


class TodoRepository:
    """
    Base interface for todo repository operations.
    """

    def create(self, todo: Todo) -> Todo:
        """Create a new todo task."""
        raise NotImplementedError

    def get(self, todo_id: int) -> Optional[Todo]:
        """Get a todo task by ID."""
        raise NotImplementedError

    def get_all(self) -> List[Todo]:
        """Get all todo tasks."""
        raise NotImplementedError

    def update(self, todo_id: int, title: str = None, description: str = None, completed: bool = None) -> Optional[Todo]:
        """Update a todo task by ID."""
        raise NotImplementedError

    def delete(self, todo_id: int) -> bool:
        """Delete a todo task by ID."""
        raise NotImplementedError