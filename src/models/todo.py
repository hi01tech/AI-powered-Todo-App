from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """
    Represents a todo task with id, title, description, and completion status.
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False