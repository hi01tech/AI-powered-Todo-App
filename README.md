# Todo Application

A colorful, command-line Todo application that manages tasks entirely in memory, demonstrating spec-driven, agentic development without manual coding.

## Overview

This is a simple console-based todo application that allows users to manage tasks with the following functionality:
- Add tasks with title and description
- View all tasks with color-coded status indicators
- Update task details
- Delete tasks by ID
- Mark tasks as complete/incomplete

All data is stored in-memory only and will be lost when the application exits.

## Features

- **Colorful Interface**: Uses colorama for a vibrant, user-friendly experience
- **Menu-driven Navigation**: Easy-to-use interface with clear options
- **Status Indicators**: Color-coded completion status ([✓] for completed, [ ] for incomplete)
- **Input Validation**: Proper error handling and validation
- **Confirmation Prompts**: Safety checks for destructive operations

## Setup

1. Ensure you have Python 3.13+ installed
2. Install dependencies: `pip install colorama`
3. Run the application: `python -m src.main`

## Usage

The application provides a colorful menu-driven interface:
1. **Add a new task** - Green text
2. **View all tasks** - Blue text
3. **Update a task** - Magenta text
4. **Delete a task** - Red text
5. **Toggle task completion** - Yellow text
6. **Exit** - White text

Follow the on-screen prompts to interact with the application.

## Example Output

```
==================================================
                  Todo Application
==================================================
1. Add a new task
2. View all tasks
3. Update a task
4. Delete a task
5. Toggle task completion
6. Exit
==================================================
```

## To run the application:
1. Make sure you have Python 3.13+ installed
2. Navigate to the project directory
3. Install dependencies: `pip install colorama`
4. Run: `python -m src.main`