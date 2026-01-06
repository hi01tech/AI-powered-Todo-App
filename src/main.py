from src.repositories.todo_repository import InMemoryTodoRepository
from src.services.todo_service import TodoService
from src.app.console_app import ConsoleApp


def main():
    """
    Main entry point for the Todo Application.
    """
    # Initialize the repository
    repository = InMemoryTodoRepository()

    # Initialize the service with the repository
    service = TodoService(repository)

    # Initialize the console application with the service
    app = ConsoleApp(service)

    # Run the application
    app.run()


if __name__ == "__main__":
    main()