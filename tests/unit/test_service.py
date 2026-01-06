import unittest
from src.models.todo import Todo
from src.repositories.todo_repository import InMemoryTodoRepository
from src.services.todo_service import TodoService


class TestTodoService(unittest.TestCase):
    """
    Unit tests for the TodoService.
    """

    def setUp(self):
        """Set up a service with a fresh repository for each test."""
        self.repository = InMemoryTodoRepository()
        self.service = TodoService(self.repository)

    def test_add_task_success(self):
        """Test adding a new task successfully."""
        result = self.service.add_task("Test Title", "Test Description")

        self.assertIsNotNone(result)
        self.assertEqual(result.title, "Test Title")
        self.assertEqual(result.description, "Test Description")
        self.assertFalse(result.completed)

        # Verify it was saved in the repository
        saved_todo = self.repository.get(result.id)
        self.assertIsNotNone(saved_todo)
        self.assertEqual(saved_todo.title, "Test Title")

    def test_add_task_without_description(self):
        """Test adding a task without description."""
        result = self.service.add_task("Test Title")

        self.assertIsNotNone(result)
        self.assertEqual(result.title, "Test Title")
        self.assertIsNone(result.description)
        self.assertFalse(result.completed)

    def test_add_task_empty_title_error(self):
        """Test that adding a task with empty title raises an error."""
        with self.assertRaises(ValueError):
            self.service.add_task("")

        with self.assertRaises(ValueError):
            self.service.add_task("   ")  # Only whitespace

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist."""
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    def test_get_all_tasks_with_data(self):
        """Test getting all tasks when some exist."""
        # Add some tasks
        self.service.add_task("First Task", "Description 1")
        self.service.add_task("Second Task", "Description 2")

        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)

        titles = [task.title for task in tasks]
        self.assertIn("First Task", titles)
        self.assertIn("Second Task", titles)

    def test_get_all_tasks_sorted_by_id(self):
        """Test that tasks are returned sorted by ID."""
        # Add tasks in non-sequential order to test sorting
        task3 = self.service.add_task("Third Task")
        task1 = self.service.add_task("First Task")
        task2 = self.service.add_task("Second Task")

        tasks = self.service.get_all_tasks()

        # Should be sorted by ID (1, 2, 3)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[2].id, 3)

    def test_update_task_success(self):
        """Test updating a task successfully."""
        original_task = self.service.add_task("Original Title", "Original Description")

        updated_task = self.service.update_task(
            original_task.id,
            title="Updated Title",
            description="Updated Description"
        )

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "Updated Title")
        self.assertEqual(updated_task.description, "Updated Description")
        self.assertFalse(updated_task.completed)  # Should remain unchanged

    def test_update_task_partial(self):
        """Test updating only some fields of a task."""
        original_task = self.service.add_task("Original Title", "Original Description")

        # Only update the title
        updated_task = self.service.update_task(original_task.id, title="Updated Title")

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "Updated Title")
        self.assertEqual(updated_task.description, "Original Description")  # Should remain unchanged
        self.assertFalse(updated_task.completed)  # Should remain unchanged

    def test_update_task_nonexistent(self):
        """Test updating a task that doesn't exist."""
        result = self.service.update_task(999, title="Updated Title")
        self.assertIsNone(result)

    def test_update_task_preserves_completion_status(self):
        """Test that updating a task preserves its completion status."""
        original_task = self.service.add_task("Original Title")
        # First, mark the task as completed
        self.service.toggle_task_status(original_task.id)

        # Update the task
        updated_task = self.service.update_task(original_task.id, title="Updated Title")

        self.assertTrue(updated_task.completed)  # Should remain completed

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        task = self.service.add_task("Test Task")

        result = self.service.delete_task(task.id)
        self.assertTrue(result)

        # Verify the task is no longer in the repository
        remaining_task = self.repository.get(task.id)
        self.assertIsNone(remaining_task)

    def test_delete_task_nonexistent(self):
        """Test deleting a task that doesn't exist."""
        result = self.service.delete_task(999)
        self.assertFalse(result)

    def test_toggle_task_status_success(self):
        """Test toggling a task's completion status."""
        task = self.service.add_task("Test Task")

        # Initially should be incomplete
        self.assertFalse(task.completed)

        # Toggle to complete
        toggled_task = self.service.toggle_task_status(task.id)
        self.assertTrue(toggled_task.completed)

        # Toggle back to incomplete
        toggled_task2 = self.service.toggle_task_status(task.id)
        self.assertFalse(toggled_task2.completed)

    def test_toggle_task_status_nonexistent(self):
        """Test toggling status of a task that doesn't exist."""
        result = self.service.toggle_task_status(999)
        self.assertIsNone(result)

    def test_toggle_task_status_multiple_times(self):
        """Test toggling a task's status multiple times."""
        task = self.service.add_task("Test Task")

        # Initial state: incomplete
        self.assertFalse(task.completed)

        # Toggle 1: complete
        task = self.service.toggle_task_status(task.id)
        self.assertTrue(task.completed)

        # Toggle 2: incomplete
        task = self.service.toggle_task_status(task.id)
        self.assertFalse(task.completed)

        # Toggle 3: complete
        task = self.service.toggle_task_status(task.id)
        self.assertTrue(task.completed)

        # Toggle 4: incomplete
        task = self.service.toggle_task_status(task.id)
        self.assertFalse(task.completed)


if __name__ == '__main__':
    unittest.main()