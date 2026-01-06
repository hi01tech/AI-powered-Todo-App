import unittest
from src.models.todo import Todo
from src.repositories.todo_repository import InMemoryTodoRepository


class TestTodoRepository(unittest.TestCase):
    """
    Unit tests for the InMemoryTodoRepository.
    """

    def setUp(self):
        """Set up a fresh repository for each test."""
        self.repository = InMemoryTodoRepository()

    def test_create_todo(self):
        """Test creating a new todo."""
        todo = Todo(id=0, title="Test Task", description="Test Description", completed=False)
        saved_todo = self.repository.create(todo)

        self.assertIsNotNone(saved_todo.id)
        self.assertEqual(saved_todo.title, "Test Task")
        self.assertEqual(saved_todo.description, "Test Description")
        self.assertEqual(saved_todo.completed, False)

    def test_create_todo_assigns_auto_id(self):
        """Test that creating a todo assigns an auto-incrementing ID."""
        todo1 = Todo(id=0, title="First Task", completed=False)
        saved_todo1 = self.repository.create(todo1)

        todo2 = Todo(id=0, title="Second Task", completed=False)
        saved_todo2 = self.repository.create(todo2)

        self.assertEqual(saved_todo1.id, 1)
        self.assertEqual(saved_todo2.id, 2)

    def test_get_existing_todo(self):
        """Test retrieving an existing todo by ID."""
        todo = Todo(id=0, title="Test Task", completed=False)
        saved_todo = self.repository.create(todo)

        retrieved_todo = self.repository.get(saved_todo.id)
        self.assertIsNotNone(retrieved_todo)
        self.assertEqual(retrieved_todo.id, saved_todo.id)
        self.assertEqual(retrieved_todo.title, saved_todo.title)

    def test_get_nonexistent_todo(self):
        """Test retrieving a todo that doesn't exist."""
        retrieved_todo = self.repository.get(999)
        self.assertIsNone(retrieved_todo)

    def test_get_all_todos_empty(self):
        """Test getting all todos when repository is empty."""
        todos = self.repository.get_all()
        self.assertEqual(len(todos), 0)

    def test_get_all_todos_with_data(self):
        """Test getting all todos when repository has data."""
        todo1 = Todo(id=0, title="First Task", completed=False)
        todo2 = Todo(id=0, title="Second Task", completed=True)

        self.repository.create(todo1)
        self.repository.create(todo2)

        todos = self.repository.get_all()
        self.assertEqual(len(todos), 2)

        titles = [todo.title for todo in todos]
        self.assertIn("First Task", titles)
        self.assertIn("Second Task", titles)

    def test_update_existing_todo(self):
        """Test updating an existing todo."""
        todo = Todo(id=0, title="Original Title", description="Original Description", completed=False)
        saved_todo = self.repository.create(todo)

        updated_todo = self.repository.update(saved_todo.id, title="Updated Title", completed=True)

        self.assertIsNotNone(updated_todo)
        self.assertEqual(updated_todo.title, "Updated Title")
        self.assertEqual(updated_todo.description, "Original Description")  # Should remain unchanged
        self.assertEqual(updated_todo.completed, True)

    def test_update_nonexistent_todo(self):
        """Test updating a todo that doesn't exist."""
        result = self.repository.update(999, title="Updated Title")
        self.assertIsNone(result)

    def test_update_partial_fields(self):
        """Test updating only some fields of a todo."""
        todo = Todo(id=0, title="Original Title", description="Original Description", completed=False)
        saved_todo = self.repository.create(todo)

        # Update only the description
        updated_todo = self.repository.update(saved_todo.id, description="Updated Description")

        self.assertIsNotNone(updated_todo)
        self.assertEqual(updated_todo.title, "Original Title")  # Should remain unchanged
        self.assertEqual(updated_todo.description, "Updated Description")
        self.assertEqual(updated_todo.completed, False)  # Should remain unchanged

    def test_delete_existing_todo(self):
        """Test deleting an existing todo."""
        todo = Todo(id=0, title="Test Task", completed=False)
        saved_todo = self.repository.create(todo)

        result = self.repository.delete(saved_todo.id)
        self.assertTrue(result)

        # Verify the todo is no longer in the repository
        retrieved_todo = self.repository.get(saved_todo.id)
        self.assertIsNone(retrieved_todo)

    def test_delete_nonexistent_todo(self):
        """Test deleting a todo that doesn't exist."""
        result = self.repository.delete(999)
        self.assertFalse(result)

    def test_delete_all_todos(self):
        """Test that deleting todos reduces the count."""
        todo1 = Todo(id=0, title="First Task", completed=False)
        todo2 = Todo(id=0, title="Second Task", completed=True)

        self.repository.create(todo1)
        self.repository.create(todo2)

        # Verify both exist
        todos = self.repository.get_all()
        self.assertEqual(len(todos), 2)

        # Delete one
        self.repository.delete(todo1.id)

        # Verify only one remains
        todos = self.repository.get_all()
        self.assertEqual(len(todos), 1)

        remaining_todo = todos[0]
        self.assertEqual(remaining_todo.title, "Second Task")


if __name__ == '__main__':
    unittest.main()