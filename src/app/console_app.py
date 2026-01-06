from typing import Optional
from ..services.todo_service import TodoService
import colorama
from colorama import Fore, Back, Style


class ConsoleApp:
    """
    Console application for the todo app with menu-driven navigation and colors.
    """

    def __init__(self, todo_service: TodoService):
        self.todo_service = todo_service
        colorama.init(autoreset=True)  # Initialize colorama

    def display_menu(self):
        """Display the main menu options with colors."""
        print(f"\n  {Fore.LIGHTBLUE_EX}{'_'*38}")
        print(f"||{Fore.LIGHTBLUE_EX}{'='*38}{Fore.WHITE}||")
        print(f"||\t\t\t\t\t||")
        print(f"||\t{Fore.YELLOW}{' '*6}Todo Application{Fore.WHITE}\t\t||")
        print(f"||\t\t\t\t\t||")
        print(f"||{Fore.LIGHTBLUE_EX}{'='*38}{Fore.WHITE}||")
        print(f"||\t\t\t\t\t||")
        print(f"||\t{Fore.LIGHTGREEN_EX}1. Add a new task\t\t{Fore.WHITE}||")
        print(f"||\t{Fore.LIGHTBLUE_EX}2. View all tasks\t\t{Fore.WHITE}||")
        print(f"||\t{Fore.LIGHTMAGENTA_EX}3. Update a task\t\t{Fore.WHITE}||")
        print(f"||\t{Fore.LIGHTRED_EX}4. Delete a task\t\t{Fore.WHITE}||")
        print(f"||\t{Fore.YELLOW}5. Marking as completed task \t{Fore.WHITE}||")
        print(f"||\t{Fore.WHITE}6. Exit\t\t\t\t||")
        print(f"||{Fore.CYAN}{'='*38}{Fore.WHITE}||")
        print(f"||{Fore.CYAN}{'_'*38}{Fore.WHITE}||")
        

    def get_user_choice(self) -> str:
        """Get and validate user menu choice."""
        try:
            choice = input(f"\n{Fore.WHITE}Enter your choice (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                return choice
            else:
                print(f"{Fore.RED}Invalid choice. Please enter a number between 1 and 6.")
                return self.get_user_choice()
        except (EOFError, KeyboardInterrupt):
            print(f"\n\n{Fore.YELLOW}Exiting application...")
            return '6'

    def add_task(self):
        """Handle adding a new task."""
        try:
            title = input(f"{Fore.CYAN}Enter task title: ").strip()
            if not title:
                print(f"{Fore.RED}Title cannot be empty.")
                return

            description = input(f"{Fore.CYAN}Enter task description (optional, press Enter to skip): ").strip()
            if not description:
                description = None

            task = self.todo_service.add_task(title, description)
            print(f"{Fore.GREEN}Task added successfully with ID: {Fore.YELLOW}{task.id}")
        except ValueError as e:
            print(f"{Fore.RED}Error: {e}")
        except Exception as e:
            print(f"{Fore.RED}An error occurred while adding the task: {e}")

    def view_tasks(self):
        """Handle viewing all tasks."""
        try:
            tasks = self.todo_service.get_all_tasks()
            if not tasks:
                print(f"{Fore.YELLOW}No tasks found.")
                return

            print(f"\n{Fore.CYAN}{'-'*38}")
            print(f"{Fore.YELLOW}\t\tAll Tasks")
            print(f"{Fore.CYAN}{'-'*38}\n")
            for task in tasks:
                status = f"{Fore.GREEN}[✓]{Style.RESET_ALL}" if task.completed else f"{Fore.RED}[ ]{Style.RESET_ALL}"
                print(f"{Fore.CYAN}ID: {Fore.WHITE}{task.id} {status} {Fore.CYAN}| Title: {Fore.WHITE}{task.title}")
                if task.description:
                    print(f"{Fore.CYAN}                Description: {Fore.WHITE}{task.description}")
            print(f"{Fore.CYAN}{'-'*38}")
        except Exception as e:
            print(f"{Fore.RED}An error occurred while retrieving tasks: {e}")

    def update_task(self):
        """Handle updating a task."""
        try:
            task_id_str = input(f"{Fore.CYAN}Enter task ID to update: ").strip()
            if not task_id_str.isdigit():
                print(f"{Fore.RED}Invalid task ID. Please enter a number.")
                return

            task_id = int(task_id_str)
            task = self.todo_service.repository.get(task_id)
            if not task:
                print(f"{Fore.RED}No task found with ID {task_id}.")
                return

            print(f"{Fore.CYAN}Current task: {Fore.WHITE}{task.title}")
            if task.description:
                print(f"{Fore.CYAN}Current description: {Fore.WHITE}{task.description}")

            new_title = input(f"{Fore.CYAN}Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
            new_title = new_title if new_title else None

            new_description = input(f"{Fore.CYAN}Enter new description (current: '{task.description or 'None'}', press Enter to keep current): ").strip()
            if new_description == "":
                new_description = None

            updated_task = self.todo_service.update_task(task_id, new_title, new_description)
            if updated_task:
                print(f"{Fore.GREEN}Task {Fore.YELLOW}{task_id}{Fore.GREEN} updated successfully.")
            else:
                print(f"{Fore.RED}Failed to update task {task_id}.")
        except Exception as e:
            print(f"{Fore.RED}An error occurred while updating the task: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        try:
            task_id_str = input(f"{Fore.CYAN}Enter task ID to delete: ").strip()
            if not task_id_str.isdigit():
                print(f"{Fore.RED}Invalid task ID. Please enter a number.")
                return

            task_id = int(task_id_str)
            task = self.todo_service.repository.get(task_id)
            if not task:
                print(f"{Fore.RED}No task found with ID {task_id}.")
                return

            # Confirm deletion
            confirmation = input(f"{Fore.RED}Are you sure you want to delete task '{task.title}'? (y/n): ").strip().lower()
            if confirmation not in ['y', 'yes']:
                print(f"{Fore.YELLOW}Deletion cancelled.")
                return

            success = self.todo_service.delete_task(task_id)
            if success:
                print(f"{Fore.GREEN}Task {Fore.YELLOW}{task_id}{Fore.GREEN} deleted successfully.")
            else:
                print(f"{Fore.RED}Failed to delete task {task_id}.")
        except Exception as e:
            print(f"{Fore.RED}An error occurred while deleting the task: {e}")

    def toggle_task_status(self):
        """Handle toggling task completion status."""
        try:
            task_id_str = input(f"{Fore.CYAN}Enter task ID to toggle: ").strip()
            if not task_id_str.isdigit():
                print(f"{Fore.RED}Invalid task ID. Please enter a number.")
                return

            task_id = int(task_id_str)
            task = self.todo_service.repository.get(task_id)
            if not task:
                print(f"{Fore.RED}No task found with ID {task_id}.")
                return

            updated_task = self.todo_service.toggle_task_status(task_id)
            if updated_task:
                status = f"{Fore.GREEN}completed{Style.RESET_ALL}" if updated_task.completed else f"{Fore.RED}incomplete{Style.RESET_ALL}"
                print(f"{Fore.GREEN}Task {Fore.YELLOW}{task_id}{Fore.GREEN} marked as {status}{Fore.GREEN}.")
            else:
                print(f"{Fore.RED}Failed to toggle status for task {task_id}.")
        except Exception as e:
            print(f"{Fore.RED}An error occurred while toggling task status: {e}")

    def run(self):
        """Main application loop."""
        print(f"\n{Fore.YELLOW}Welcome to the Todo Application!")
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.toggle_task_status()
            elif choice == '6':
                print(f"\n{Fore.CYAN}Thank you for using the Todo Application. Goodbye!")
                break

            # Pause to let user see the result before showing the menu again
            input(f"{Fore.CYAN}Press Enter to continue...")