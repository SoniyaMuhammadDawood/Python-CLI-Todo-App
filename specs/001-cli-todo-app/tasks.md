# Implementation Tasks: CLI To-Do Application

**Feature**: CLI To-Do Application | **Branch**: `001-cli-todo-app` | **Date**: 30 December 2025
**Input**: Feature specification and implementation plan from `/specs/001-cli-todo-app/`

## Implementation Strategy

**MVP First**: Implement User Story 1 (Add New Tasks) as the minimum viable product, ensuring core functionality works before adding additional features.

**Incremental Delivery**: Each user story builds upon the previous ones, with independent testability at each phase.

## Dependencies

- User Story 1 (Add Tasks) → Foundation for all other stories
- User Story 2 (View Tasks) → Required for all other stories to verify functionality
- User Story 6 (Menu Navigation) → Required for all other stories to access functionality

## Parallel Execution Examples

- [P] Tasks within the same user story that operate on different files (e.g., models, CLI, utils)
- [P] Documentation tasks that don't depend on implementation completion

---

## Phase 1: Setup

**Goal**: Initialize project structure and dependencies

- [X] T001 Create project directory structure per implementation plan
- [X] T002 Create pyproject.toml with Python 3.13+ requirement and basic dependencies
- [X] T003 Create src directory and all required Python files (main.py, cli.py, models.py, manager.py, utils.py)
- [X] T004 Create README.md with project description
- [X] T005 Create QWEN.md with project context
- [X] T006 Create CONSTITUTION.md with project principles
- [X] T007 Initialize UV environment and sync dependencies

## Phase 2: Foundational Components

**Goal**: Implement core models and task management logic that all user stories depend on

- [X] T008 [P] Implement Task class in src/models.py with id, title, description, completed fields
- [X] T009 [P] Implement TaskManager class in src/manager.py with in-memory storage
- [X] T010 [P] Implement add_task method in TaskManager with unique ID generation
- [X] T011 [P] Implement get_all_tasks method in TaskManager
- [X] T012 [P] Implement get_task_by_id method in TaskManager
- [X] T013 [P] Implement validation for task titles (non-empty, no whitespace only)
- [X] T014 [P] Create basic CLI menu structure in src/cli.py with placeholder options

## Phase 3: User Story 1 - Add New Tasks (Priority: P1)

**Goal**: Enable users to add tasks with title and optional description, assigning unique incremental IDs

**Independent Test**: Can be fully tested by adding a new task with a title and optional description, and verifying that it appears in the task list with a unique ID.

**Acceptance Scenarios**:
1. Given I am at the main menu, When I select "Add Task", Then I am prompted to enter a title and optional description, and the task is added with a unique incremental ID
2. Given I am adding a task, When I enter only a title (no description), Then the task is created with just the title and assigned a unique ID

- [X] T015 [P] [US1] Implement add_task CLI interface in src/cli.py
- [X] T016 [P] [US1] Implement user input prompts for title and description in src/cli.py
- [X] T017 [US1] Connect CLI add_task to TaskManager.add_task method
- [X] T018 [US1] Add error handling for empty title validation
- [X] T019 [US1] Test adding tasks with only title (no description)
- [X] T020 [US1] Verify unique incremental ID assignment for each new task

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Display all tasks with ID, title, description, and visually distinguishable status

**Independent Test**: Can be fully tested by viewing the task list and verifying that all tasks are displayed with their ID, title, description, and status clearly visible.

**Acceptance Scenarios**:
1. Given I have multiple tasks in the system, When I select "View Tasks", Then all tasks are displayed with ID, title, description, and status (completed/pending) with visual distinction
2. Given I have no tasks in the system, When I select "View Tasks", Then I see a message indicating there are no tasks

- [X] T021 [P] [US2] Implement view_tasks CLI interface in src/cli.py
- [X] T022 [P] [US2] Implement task display formatting with ID, title, description, and status indicators
- [X] T023 [US2] Use visual indicators (✔/✘) for completed/pending status
- [X] T024 [US2] Handle case when no tasks exist
- [X] T025 [US2] Connect CLI view_tasks to TaskManager.get_all_tasks method
- [X] T026 [US2] Test viewing tasks with different completion statuses

## Phase 5: User Story 6 - Navigate Menu with Arrow Keys (Priority: P2)

**Goal**: Enable arrow-key navigation (↑ ↓ Enter) for menu selection

**Independent Test**: Can be fully tested by navigating through the menu options using arrow keys and selecting options with Enter.

**Acceptance Scenarios**:
1. Given I am at the main menu, When I press the up/down arrow keys, Then the selection moves between menu options
2. Given I have selected a menu option, When I press Enter, Then the selected function is executed

- [X] T027 [P] [US6] Research and select appropriate library for terminal input handling (prompt_toolkit or keyboard)
- [X] T028 [P] [US6] Install required dependency for arrow key support in pyproject.toml
- [X] T029 [US6] Implement arrow-key navigation in src/cli.py
- [X] T030 [US6] Add visual highlighting for selected menu option
- [X] T031 [US6] Implement Enter key selection functionality
- [X] T032 [US6] Test menu navigation with arrow keys and Enter selection

## Phase 6: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Allow users to select a task by ID and toggle its completion status

**Independent Test**: Can be fully tested by marking a task as complete and verifying the status changes in the task list, then marking it incomplete again.

**Acceptance Scenarios**:
1. Given I have a pending task, When I select "Mark Task Complete/Incomplete" and choose the task ID, Then the task status changes to completed
2. Given I have a completed task, When I select "Mark Task Complete/Incomplete" and choose the task ID, Then the task status changes to pending

- [X] T033 [P] [US3] Implement toggle_task_completion method in TaskManager
- [X] T034 [P] [US3] Implement mark_task CLI interface in src/cli.py
- [X] T035 [US3] Add user input for task ID in mark_task functionality
- [X] T036 [US3] Connect CLI mark_task to TaskManager.toggle_task_completion method
- [X] T037 [US3] Validate that task ID exists before toggling
- [X] T038 [US3] Test toggling task status from pending to complete and back

## Phase 7: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Allow users to select a task by ID and modify its title or description

**Independent Test**: Can be fully tested by updating a task's title or description and verifying the changes are reflected in the task list.

**Acceptance Scenarios**:
1. Given I have an existing task, When I select "Update Task" and enter the task ID, Then I can modify the title and/or description
2. Given I am updating a task, When I enter new details, Then the task is updated with the new information

- [X] T039 [P] [US4] Implement update_task method in TaskManager
- [X] T040 [P] [US4] Implement update_task CLI interface in src/cli.py
- [X] T041 [US4] Add user input for task ID and new title/description in update functionality
- [X] T042 [US4] Connect CLI update_task to TaskManager.update_task method
- [X] T043 [US4] Validate that task ID exists before updating
- [X] T044 [US4] Test updating task title and description

## Phase 8: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Allow users to select a task by ID and remove it from the system after confirmation

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

**Acceptance Scenarios**:
1. Given I have an existing task, When I select "Delete Task" and enter the task ID, Then I am prompted for confirmation before the task is deleted
2. Given I am deleting a task, When I confirm the deletion, Then the task is removed from the system

- [X] T045 [P] [US5] Implement delete_task method in TaskManager
- [X] T046 [P] [US5] Implement delete_task CLI interface in src/cli.py
- [X] T047 [US5] Add user input for task ID in delete functionality
- [X] T048 [US5] Implement confirmation prompt before deletion
- [X] T049 [US5] Connect CLI delete_task to TaskManager.delete_task method
- [X] T050 [US5] Validate that task ID exists before deletion
- [X] T051 [US5] Test task deletion with confirmation

## Phase 9: Error Handling & Validation

**Goal**: Handle invalid input gracefully and display meaningful error messages

- [X] T052 [P] Implement input validation for all user inputs
- [X] T053 [P] Add error handling for invalid task IDs
- [X] T054 [P] Add error messages for non-existent task IDs
- [X] T055 [P] Handle empty or whitespace-only titles
- [X] T056 [P] Add try-catch blocks for potential exceptions
- [X] T057 [P] Implement graceful error recovery

## Phase 10: UI Polish

**Goal**: Enhance user experience with visual improvements

- [X] T058 [P] Implement screen clearing between menu actions
- [X] T059 [P] Add consistent formatting for task display
- [X] T060 [P] Add success messages after operations
- [X] T061 [P] Improve menu visual presentation
- [X] T062 [P] Add loading indicators if needed for operations

## Phase 11: Documentation

**Goal**: Complete project documentation

- [X] T063 [P] Complete README.md with setup and usage instructions
- [X] T064 [P] Update QWEN.md with implementation details
- [X] T065 [P] Add usage examples to README.md
- [X] T066 [P] Document keyboard shortcuts in README.md

## Phase 12: Final Review & Testing

**Goal**: Ensure all specifications are satisfied and application works as expected

- [X] T067 [P] Run complete application flow test
- [X] T068 [P] Verify all functional requirements are met
- [X] T069 [P] Test all user stories independently
- [X] T070 [P] Verify performance goals (startup time <2s, response time <100ms)
- [X] T071 [P] Verify in-memory storage constraint is followed
- [X] T072 [P] Final code review for clean code principles
- [X] T073 [P] Update CONSTITUTION.md with any learnings
- [X] T074 [P] Run application demo to verify all features work together