import unittest
from src.models.todo import Todo


class TestTodo(unittest.TestCase):
    """
    Unit tests for the Todo model.
    """

    def test_todo_creation(self):
        """Test creating a Todo instance."""
        todo = Todo(id=1, title="Test Task", description="Test Description", completed=False)
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test Task")
        self.assertEqual(todo.description, "Test Description")
        self.assertEqual(todo.completed, False)

    def test_todo_creation_with_defaults(self):
        """Test creating a Todo instance with default values."""
        todo = Todo(id=1, title="Test Task")
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test Task")
        self.assertIsNone(todo.description)
        self.assertEqual(todo.completed, False)

    def test_todo_completion_toggle(self):
        """Test toggling the completion status of a Todo."""
        todo = Todo(id=1, title="Test Task", completed=False)
        self.assertFalse(todo.completed)

        todo.completed = True
        self.assertTrue(todo.completed)

    def test_todo_title_update(self):
        """Test updating the title of a Todo."""
        todo = Todo(id=1, title="Old Title")
        self.assertEqual(todo.title, "Old Title")

        todo.title = "New Title"
        self.assertEqual(todo.title, "New Title")

    def test_todo_description_update(self):
        """Test updating the description of a Todo."""
        todo = Todo(id=1, title="Test Task", description="Old Description")
        self.assertEqual(todo.description, "Old Description")

        todo.description = "New Description"
        self.assertEqual(todo.description, "New Description")


if __name__ == '__main__':
    unittest.main()