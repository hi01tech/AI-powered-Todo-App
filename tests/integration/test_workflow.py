import unittest
from src.models.todo import Todo
from src.repositories.todo_repository import InMemoryTodoRepository
from src.services.todo_service import TodoService


class TestTodoWorkflow(unittest.TestCase):
    """
    Integration tests for the complete todo workflow.
    """

    def setUp(self):
        """Set up a service with a fresh repository for each test."""
        self.repository = InMemoryTodoRepository()
        self.service = TodoService(self.repository)

    def test_full_crud_workflow(self):
        """Test the complete CRUD workflow: Create, Read, Update, Delete."""
        # 1. Create a task
        created_task = self.service.add_task("Test Task", "Test Description")
        self.assertIsNotNone(created_task)
        self.assertEqual(created_task.title, "Test Task")
        self.assertEqual(created_task.description, "Test Description")
        self.assertFalse(created_task.completed)

        # 2. Read all tasks (should have 1)
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Task")

        # 3. Update the task
        updated_task = self.service.update_task(created_task.id, title="Updated Task", description="Updated Description")
        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "Updated Task")
        self.assertEqual(updated_task.description, "Updated Description")

        # 4. Delete the task
        delete_result = self.service.delete_task(created_task.id)
        self.assertTrue(delete_result)

        # 5. Verify the task is gone
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    def test_toggle_completion_workflow(self):
        """Test toggling task completion status through the full workflow."""
        # Create a task
        task = self.service.add_task("Test Task")
        self.assertFalse(task.completed)

        # Toggle to completed
        toggled_task = self.service.toggle_task_status(task.id)
        self.assertTrue(toggled_task.completed)

        # Toggle back to incomplete
        toggled_task2 = self.service.toggle_task_status(task.id)
        self.assertFalse(toggled_task2.completed)

        # Verify the final state
        final_task = self.repository.get(task.id)
        self.assertIsNotNone(final_task)
        self.assertFalse(final_task.completed)

    def test_multiple_tasks_workflow(self):
        """Test workflow with multiple tasks."""
        # Add multiple tasks
        task1 = self.service.add_task("Task 1", "Description 1")
        task2 = self.service.add_task("Task 2", "Description 2")
        task3 = self.service.add_task("Task 3", "Description 3")

        # Verify all tasks exist
        all_tasks = self.service.get_all_tasks()
        self.assertEqual(len(all_tasks), 3)

        # Update one task
        updated_task = self.service.update_task(task2.id, title="Updated Task 2")
        self.assertEqual(updated_task.title, "Updated Task 2")

        # Toggle completion of another task
        completed_task = self.service.toggle_task_status(task3.id)
        self.assertTrue(completed_task.completed)

        # Delete one task
        delete_result = self.service.delete_task(task1.id)
        self.assertTrue(delete_result)

        # Verify remaining tasks
        remaining_tasks = self.service.get_all_tasks()
        self.assertEqual(len(remaining_tasks), 2)

        remaining_titles = [t.title for t in remaining_tasks]
        self.assertIn("Updated Task 2", remaining_titles)
        self.assertIn("Task 3", remaining_titles)

    def test_task_validation_workflow(self):
        """Test workflow with validation and error handling."""
        # Try to add a task with empty title (should raise error)
        with self.assertRaises(ValueError):
            self.service.add_task("")

        # Verify no tasks were added
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 0)

        # Add a valid task
        valid_task = self.service.add_task("Valid Task")
        self.assertIsNotNone(valid_task)

        # Try to update a non-existent task (should return None)
        result = self.service.update_task(999, title="Invalid Update")
        self.assertIsNone(result)

        # Try to delete a non-existent task (should return False)
        delete_result = self.service.delete_task(999)
        self.assertFalse(delete_result)

        # Try to toggle status of a non-existent task (should return None)
        toggle_result = self.service.toggle_task_status(999)
        self.assertIsNone(toggle_result)

    def test_completion_preservation_workflow(self):
        """Test that completion status is preserved during updates."""
        # Add a task and mark it as completed
        task = self.service.add_task("Test Task")
        completed_task = self.service.toggle_task_status(task.id)
        self.assertTrue(completed_task.completed)

        # Update the task details (but not completion status)
        updated_task = self.service.update_task(task.id, title="Updated Task", description="Updated Description")
        self.assertTrue(updated_task.completed)  # Should still be completed

        # Verify through repository directly
        repo_task = self.repository.get(task.id)
        self.assertTrue(repo_task.completed)

    def test_concurrent_operations_workflow(self):
        """Test multiple operations happening in sequence."""
        # Add several tasks
        tasks = []
        for i in range(5):
            task = self.service.add_task(f"Task {i+1}", f"Description {i+1}")
            tasks.append(task)

        # Verify all exist
        all_tasks = self.service.get_all_tasks()
        self.assertEqual(len(all_tasks), 5)

        # Mark some as completed
        self.service.toggle_task_status(tasks[0].id)  # Task 1 completed
        self.service.toggle_task_status(tasks[2].id)  # Task 3 completed
        self.service.toggle_task_status(tasks[4].id)  # Task 5 completed

        # Update some tasks
        self.service.update_task(tasks[1].id, title="Updated Task 2")
        self.service.update_task(tasks[3].id, description="Updated Description 4")

        # Delete some tasks
        self.service.delete_task(tasks[1].id)  # Delete updated Task 2
        self.service.delete_task(tasks[3].id)  # Delete Task 4

        # Verify final state: should have 3 tasks left (0, 2, 4)
        final_tasks = self.service.get_all_tasks()
        self.assertEqual(len(final_tasks), 3)

        # Check that the right tasks remain and have correct status
        final_ids = [t.id for t in final_tasks]
        final_titles = [t.title for t in final_tasks]

        # The remaining tasks should be the ones that weren't deleted
        # Their IDs depend on the internal ID generation, so check by content
        completed_tasks = [t for t in final_tasks if t.completed]
        incomplete_tasks = [t for t in final_tasks if not t.completed]

        self.assertEqual(len(completed_tasks), 3)  # Tasks 0, 2, 4 were marked as completed
        self.assertEqual(len(incomplete_tasks), 0)  # Actually, only 3 total tasks remain


if __name__ == '__main__':
    unittest.main()