# Todo Application Implementation Plan

## 1. Overview

This plan outlines the implementation of the in-memory Python console todo application using a layered service-repository architecture. The implementation will follow a phased approach with clear separation of concerns between UI, business logic, and data management layers.

## 2. Architecture

### 2.1 Pattern: Layered Service-Repository Architecture

The application will be structured in three distinct layers:

#### 2.1.1 UI Layer (CLI REPL)
- Handles user input/output
- Provides interactive console interface
- Manages menu-driven navigation
- Performs input validation and error handling

#### 2.1.2 Service Layer (Business Logic)
- Manages task rules and state transitions
- Implements the core business logic for all 5 required operations
- Coordinates between UI and repository layers
- Ensures data integrity and validation

#### 2.1.3 Repository Layer (Data)
- Provides in-memory storage using dictionary `{int: Todo}` for O(1) lookups
- Handles all data operations (create, read, update, delete)
- Manages the task collection and ID generation

### 2.2 Modeling
- Using SQLModel-compatible dataclasses to ensure Phase II readiness
- Maintaining "Web-Agnostic" logic for potential FastAPI integration in Phase II

## 3. Implementation Phases

### Phase 1: Setup
- Initialize UV environment
- Create project scaffolding
- Set up directory structure
- Configure code formatting tools (ruff/black)
- Create requirements/dependency files

### Phase 2: Foundation
- Implement `Todo` model with required attributes (ID, title, description, completion status)
- Create `InMemoryRepository` with dictionary-based storage
- Implement ID generation strategy (auto-incrementing integers)
- Add basic data access methods (get, get_all, create, update, delete)

### Phase 3: Logic
- Implement `TodoService` with business logic for all 5 operations:
  - Add task with title and description
  - View all tasks with status
  - Update task details (title/description)
  - Delete task by ID
  - Mark task as complete/incomplete
- Add validation and error handling
- Implement ID existence validation

### Phase 4: Interface
- Create interactive console loop
- Implement menu-driven navigation
- Add input validation and sanitization
- Design status indicators for completed/incomplete tasks
- Implement graceful exit functionality

### Phase 5: Quality
- Perform code linting and formatting
- Conduct "Clean Code" refactor
- Test all 5 operations thoroughly
- Verify error handling and edge cases
- Document the codebase

## 4. Key Decisions & Tradeoffs

### 4.1 ID Strategy: Auto-incrementing Integers vs. UUIDs
- **Choice**: Integers for Phase I (UX simplicity)
- **Tradeoff**: Migration to UUID/Serial in Phase II (Postgres)
- **Rationale**: Integer IDs are simpler for console application and easier for users to remember

### 4.2 Storage: Simple List vs. Dictionary
- **Choice**: Dictionary (`{int: Todo}`)
- **Tradeoff**: Faster lookups by ID, slightly higher memory overhead
- **Rationale**: O(1) lookup performance is critical for responsive console application

### 4.3 Update Logic: Full overwrite vs. Partial update
- **Choice**: Partial updates (via input defaults)
- **Rationale**: Allows users to update specific fields without re-entering all data

## 5. Technical Details

### 5.1 Tooling
- Language: Python 3.13+
- Package management: UV
- Formatting: Strict PEP 8 via `ruff` or `black`
- Standard library preferred unless clearly justified

### 5.2 Data Model
```python
class Todo:
    id: int (auto-generated)
    title: str (required)
    description: str (optional)
    completed: bool (default: False)
```

### 5.3 Repository Interface
- `create(todo: Todo) -> Todo`: Add a new task
- `get(todo_id: int) -> Optional[Todo]`: Get task by ID
- `get_all() -> List[Todo]`: Get all tasks
- `update(todo_id: int, title: str = None, description: str = None, completed: bool = None) -> Optional[Todo]`: Update task
- `delete(todo_id: int) -> bool`: Delete task by ID

### 5.4 Service Interface
- `add_task(title: str, description: str = None) -> Todo`: Add a new task
- `get_all_tasks() -> List[Todo]`: Get all tasks
- `update_task(todo_id: int, title: str = None, description: str = None) -> Optional[Todo]`: Update task details
- `delete_task(todo_id: int) -> bool`: Delete task by ID
- `toggle_task_status(todo_id: int) -> Optional[Todo]`: Toggle completion status

## 6. Testing Strategy

### 6.1 Input Validation Tests
- Test with non-numeric IDs
- Test with empty titles
- Test with long descriptions
- Test with invalid commands in menu

### 6.2 Integrity Tests
- Verify that "Delete" removes the specific ID and doesn't shift others
- Verify that updates only affect the intended task
- Verify that completion status toggling works correctly

### 6.3 Persistence Tests
- Verify state remains consistent across all 5 menu actions during runtime
- Test consecutive operations to ensure state integrity
- Verify that task IDs remain consistent after operations

## 7. Success Criteria

### 7.1 Functional Requirements
- All 5 basic features implemented and tested:
  - Add task (title, description)
  - View all tasks with clear status indicators
  - Update task details
  - Delete task by ID
  - Mark task as complete/incomplete

### 7.2 Non-Functional Requirements
- Application runs fully in memory (no file system, no database)
- Console app behaves deterministically
- Business logic is separated from I/O logic
- Codebase follows clean code principles

### 7.3 Quality Requirements
- Code passes linting and formatting checks
- All acceptance criteria from specification are met
- Error handling provides user-friendly messages
- Console interface is intuitive and responsive

## 8. Implementation Timeline

Each phase should be implemented and tested before proceeding to the next:
1. Setup (1 day)
2. Foundation (1-2 days)
3. Logic (2-3 days)
4. Interface (1-2 days)
5. Quality (1 day)

## 9. Risk Mitigation

- Implement and test each layer independently before integration
- Maintain "Web-Agnostic" logic to ensure Phase II compatibility
- Use comprehensive error handling to ensure application stability
- Regular testing throughout implementation to catch issues early