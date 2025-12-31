---

description: "Task list for CLI todo application implementation"
---

# Tasks: Command-Line Todo Application

**Input**: Design documents from `/specs/001-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, contracts/cli-interface.md

**Tests**: Manual console testing per spec NFR-019. No automated unit tests in MVP deliverable.

**Organization**: Tasks grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root
- Paths shown below assume single project structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure with src/ folder
- [ ] T002 Create empty src/__init__.py package marker file
- [ ] T003 Create empty src/models.py file for Task dataclass
- [ ] T004 Create empty src/todo_service.py file for TodoService class
- [ ] T005 Create empty src/main.py file for CLI interface

**Checkpoint**: Project structure ready - foundational work can begin

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 [P] Implement Task dataclass in src/models.py with fields: id (int), title (str), description (str), is_complete (bool)
- [ ] T007 [P] Add toggle_complete() method to Task class in src/models.py
- [ ] T008 [P] Add __str__() method to Task class in src/models.py for formatted display output
- [ ] T009 Implement TodoService class initialization in src/todo_service.py with _tasks list and _next_id counter
- [ ] T010 Implement add_task(title, description) method in src/todo_service.py with ID auto-increment and ValueError for empty title
- [ ] T011 [P] Implement get_all_tasks() method in src/todo_service.py returning list[Task]
- [ ] T012 [P] Implement get_task_by_id(task_id) method in src/todo_service.py returning Task or None
- [ ] T013 Create main() function skeleton in src/main.py with TodoService instantiation and infinite menu loop
- [ ] T014 Implement display_menu() function in src/main.py showing options 1-5 and 0 for exit

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Task Creation (Priority: P1) 🎯 MVP

**Goal**: Enable users to create tasks with title and optional description, auto-assign IDs, set default incomplete status

**Independent Test**: Launch app, add task "Buy milk" with description "Whole milk, 2 liters", verify ID 1 assigned, status incomplete, success message shown

### Implementation for User Story 1

- [ ] T015 [US1] Implement handle_add() function in src/main.py prompting for title and description
- [ ] T016 [US1] Add title validation in handle_add() in src/main.py: check non-empty, re-prompt if empty with error message
- [ ] T017 [US1] Add TodoService.add_task() call in handle_add() in src/main.py with try/except for ValueError
- [ ] T018 [US1] Display success message "✓ Task {id} added successfully!" in handle_add() in src/main.py
- [ ] T019 [US1] Wire handle_add() to menu choice 1 in main() function in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional - users can add tasks and see success confirmation

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Display all tasks in readable table format with ID, status, title, description; show "No tasks yet" if empty

**Independent Test**: Add 3 tasks (1 complete, 2 incomplete via manual toggle in service for testing), select "List all tasks", verify table shows all tasks with correct status symbols [ ] and [x]

### Implementation for User Story 2

- [ ] T020 [US2] Implement handle_list() function in src/main.py calling TodoService.get_all_tasks()
- [ ] T021 [US2] Add empty list check in handle_list() in src/main.py displaying "No tasks yet. Add a task to get started!"
- [ ] T022 [US2] Add table header display in handle_list() in src/main.py with columns: ID, Status, Title, Description
- [ ] T023 [US2] Add table separator line in handle_list() in src/main.py (dashes)
- [ ] T024 [US2] Add task iteration and formatted display in handle_list() in src/main.py using Task.__str__()
- [ ] T025 [US2] Wire handle_list() to menu choice 2 in main() function in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work - users can add tasks and view them in formatted table

---

## Phase 5: User Story 3 - Toggle Task Completion (Priority: P2)

**Goal**: Allow users to mark tasks complete/incomplete by ID with status toggle

**Independent Test**: Add task, toggle it complete (verify [x]), toggle again to incomplete (verify [ ]), test invalid ID shows error

### Implementation for User Story 3

- [ ] T026 [US3] Implement delete_task(task_id) method in src/todo_service.py returning bool (True if found and deleted, False otherwise)
- [ ] T027 [US3] Implement toggle_complete(task_id) method in src/todo_service.py returning bool (True if found and toggled, False otherwise)
- [ ] T028 [US3] Implement handle_toggle() function in src/main.py prompting for task ID
- [ ] T029 [US3] Add ID input validation in handle_toggle() in src/main.py with try/except for int() conversion
- [ ] T030 [US3] Add TodoService.get_task_by_id() call in handle_toggle() in src/main.py to check current status before toggle
- [ ] T031 [US3] Add TodoService.toggle_complete() call in handle_toggle() in src/main.py
- [ ] T032 [US3] Display appropriate success message in handle_toggle() in src/main.py: "✓ Task {id} marked as COMPLETE" or "✓ Task {id} marked as INCOMPLETE"
- [ ] T033 [US3] Display error message for invalid ID in handle_toggle() in src/main.py: "✗ Error: Task ID {id} not found"
- [ ] T034 [US3] Display error message for non-integer input in handle_toggle() in src/main.py: "✗ Error: Please enter a valid task ID (integer)"
- [ ] T035 [US3] Wire handle_toggle() to menu choice 5 in main() function in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work - users can add, view, and toggle completion

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

**Goal**: Allow users to update task title and/or description by ID with validation

**Independent Test**: Add task "Buy milk", update title to "Buy almond milk" and description to "Organic", verify changes persist when listing tasks

### Implementation for User Story 4

- [ ] T036 [US4] Implement update_task(task_id, title, description) method in src/todo_service.py returning bool (True if found and updated, False otherwise)
- [ ] T037 [US4] Implement handle_update() function in src/main.py prompting for task ID
- [ ] T038 [US4] Add ID input validation in handle_update() in src/main.py with try/except for int() conversion
- [ ] T039 [US4] Add prompts for new title and description in handle_update() in src/main.py with "press Enter to keep current" instructions
- [ ] T040 [US4] Add new title validation in handle_update() in src/main.py: if provided (not just Enter), must be non-empty
- [ ] T041 [US4] Add TodoService.update_task() call in handle_update() in src/main.py passing only changed fields
- [ ] T042 [US4] Display success message in handle_update() in src/main.py: "✓ Task {id} updated successfully!"
- [ ] T043 [US4] Display error message for invalid ID in handle_update() in src/main.py: "✗ Error: Task ID {id} not found"
- [ ] T044 [US4] Display error message for empty new title in handle_update() in src/main.py: "✗ Error: Title cannot be empty"
- [ ] T045 [US4] Wire handle_update() to menu choice 3 in main() function in src/main.py

**Checkpoint**: At this point, User Stories 1-4 should work - users can add, view, toggle, and update tasks

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Allow users to delete tasks by ID with confirmation of removal

**Independent Test**: Add tasks 1, 2, 3, delete task 2, verify only tasks 1 and 3 remain with unchanged IDs

### Implementation for User Story 5

- [ ] T046 [US5] Implement handle_delete() function in src/main.py prompting for task ID
- [ ] T047 [US5] Add ID input validation in handle_delete() in src/main.py with try/except for int() conversion
- [ ] T048 [US5] Add TodoService.delete_task() call in handle_delete() in src/main.py
- [ ] T049 [US5] Display success message in handle_delete() in src/main.py: "✓ Task {id} deleted successfully!"
- [ ] T050 [US5] Display error message for invalid ID in handle_delete() in src/main.py: "✗ Error: Task ID {id} not found"
- [ ] T051 [US5] Display error message for non-integer input in handle_delete() in src/main.py: "✗ Error: Please enter a valid task ID (integer)"
- [ ] T052 [US5] Wire handle_delete() to menu choice 4 in main() function in src/main.py

**Checkpoint**: All user stories (1-5) should now be independently functional - complete CRUD + toggle operations

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and finalize application

- [ ] T053 Add exit handler for menu choice 0 in main() function in src/main.py displaying "Goodbye!" and calling sys.exit(0)
- [ ] T054 Add invalid menu choice handling in main() function in src/main.py displaying "Invalid choice. Please enter a number from 0-5."
- [ ] T055 Add type hints to all function signatures across all files (src/models.py, src/todo_service.py, src/main.py)
- [ ] T056 Add Google-style docstrings to all classes and functions across all files
- [ ] T057 Verify PEP 8 compliance across all files using linter (pylint or flake8)
- [ ] T058 Test all edge cases from spec.md edge cases section (empty title, non-integer ID, invalid menu choice, empty task list, long inputs, ID gaps)
- [ ] T059 Verify text truncation in Task.__str__() in src/models.py (title max 25 chars, description max 30 chars with "...")
- [ ] T060 Run manual acceptance testing for all 20 scenarios from spec.md (4 per user story)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion (T001-T005) - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion (T006-T014)
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P1 → P2 → P3 → P3)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1 - Add Task)**: Can start after Foundational (T014) - No dependencies on other stories
  - Requires: Task model (T006-T008), TodoService.add_task() (T010), menu skeleton (T013-T014)

- **User Story 2 (P1 - View Tasks)**: Can start after Foundational (T014) - Depends on Task.__str__() (T008) but can work independently
  - Requires: Task.__str__() (T008), TodoService.get_all_tasks() (T011), menu skeleton (T013-T014)
  - Note: To test with complete tasks, you can manually toggle in service layer or wait for US3

- **User Story 3 (P2 - Toggle)**: Can start after Foundational (T014) - Independent but integrates with US1 and US2
  - Requires: TodoService.toggle_complete() (T027), get_task_by_id() (T012), menu skeleton (T013-T014)

- **User Story 4 (P3 - Update)**: Can start after Foundational (T014) - Independent but needs tasks from US1 to test
  - Requires: TodoService.update_task() (T036), get_task_by_id() (T012), menu skeleton (T013-T014)

- **User Story 5 (P3 - Delete)**: Can start after Foundational (T014) - Independent but needs tasks from US1 to test
  - Requires: TodoService.delete_task() (T026), menu skeleton (T013-T014)

### Within Each User Story

- Foundational tasks (Phase 2) must complete before any story work begins
- Service methods before UI handlers
- Input validation within UI handlers
- Wiring to menu last within each story

### Parallel Opportunities

- **Setup tasks (T001-T005)**: Can all run in parallel (creating empty files)
- **Foundational tasks marked [P]**: T006-T008 (Task model methods), T011-T012 (service getters) can run in parallel after T006
- **Once Foundational completes**: All 5 user stories can start in parallel by different developers
  - US1 (T015-T019): Add task workflow
  - US2 (T020-T025): List tasks workflow
  - US3 (T026-T035): Toggle workflow (after T026-T027 service methods)
  - US4 (T036-T045): Update workflow (after T036 service method)
  - US5 (T046-T052): Delete workflow
- **Polish tasks (T055-T057)**: Documentation and linting can run in parallel

---

## Parallel Example: Foundational Phase

```bash
# After T001-T005 complete, launch these in parallel:
Task T006: "Implement Task dataclass in src/models.py..."
Task T007: "Add toggle_complete() method in src/models.py..."
Task T008: "Add __str__() method in src/models.py..."

# After T009-T010 complete, launch these in parallel:
Task T011: "Implement get_all_tasks() in src/todo_service.py..."
Task T012: "Implement get_task_by_id() in src/todo_service.py..."
```

## Parallel Example: User Stories (After Foundational Complete)

```bash
# Developer A works on User Story 1:
Tasks T015-T019: Add task feature

# Developer B works on User Story 2:
Tasks T020-T025: List tasks feature

# Developer C works on User Story 3:
Tasks T026-T035: Toggle completion feature

# All three stories can complete independently and integrate seamlessly
```

---

## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup (T001-T005)
2. Complete Phase 2: Foundational (T006-T014) - CRITICAL - blocks all stories
3. Complete Phase 3: User Story 1 (T015-T019) - Add tasks
4. Complete Phase 4: User Story 2 (T020-T025) - View tasks
5. **STOP and VALIDATE**: Test add and view features independently with edge cases
6. Deploy/demo if ready - you now have a working MVP!

**MVP Scope**: 14 foundational + 5 (US1) + 6 (US2) = 25 tasks

### Incremental Delivery

1. Complete Setup + Foundational (T001-T014) → Foundation ready
2. Add User Story 1 (T015-T019) + User Story 2 (T020-T025) → Test independently → Deploy/Demo (MVP! ✅)
3. Add User Story 3 (T026-T035) → Test independently → Deploy/Demo (now with completion tracking)
4. Add User Story 4 (T036-T045) → Test independently → Deploy/Demo (now with updates)
5. Add User Story 5 (T046-T052) → Test independently → Deploy/Demo (now with delete)
6. Add Polish (T053-T060) → Final validation → Deploy/Demo (complete app ✅)

**Each increment adds value without breaking previous stories**

### Parallel Team Strategy

With multiple developers:

1. **Team completes Setup + Foundational together** (T001-T014)
2. **Once Foundational is done**, split into parallel workstreams:
   - Developer A: User Story 1 (T015-T019)
   - Developer B: User Story 2 (T020-T025)
   - Developer C: User Story 3 (T026-T035)
   - Developer D: User Story 4 (T036-T045)
   - Developer E: User Story 5 (T046-T052)
3. **Stories complete and integrate independently**
4. **Team reconvenes for Polish** (T053-T060)

---

## Quality Rules (Applied to Every Task)

- **Type Hints**: All function signatures must include type hints (e.g., `def add_task(title: str, description: str = "") -> Task`)
- **Docstrings**: Google-style docstrings required for all public classes and functions
- **PEP 8**: Strict compliance with PEP 8 style guide
- **Function Size**: Keep functions focused (< 30 lines ideal, < 50 maximum)
- **Meaningful Names**: No single-letter variables except loop counters (i, j)
- **No Global Variables**: Use class instances for state (TodoService manages _tasks, _next_id)
- **Separation of Concerns**:
  - models.py: Data structure only, no I/O
  - todo_service.py: Business logic only, no printing
  - main.py: UI only, all input/output here
- **Error Handling**:
  - Service layer: Raise ValueError for business rule violations
  - CLI layer: Catch exceptions, validate inputs, display errors
  - Never crash on invalid input
- **Return Values**: Service methods return values for CLI to display (no printing in service)

---

## Task Count Summary

- **Phase 1 (Setup)**: 5 tasks (T001-T005)
- **Phase 2 (Foundational)**: 9 tasks (T006-T014) - BLOCKS all stories
- **Phase 3 (US1 - Add Task)**: 5 tasks (T015-T019)
- **Phase 4 (US2 - View Tasks)**: 6 tasks (T020-T025)
- **Phase 5 (US3 - Toggle)**: 10 tasks (T026-T035)
- **Phase 6 (US4 - Update)**: 10 tasks (T036-T045)
- **Phase 7 (US5 - Delete)**: 7 tasks (T046-T052)
- **Phase 8 (Polish)**: 8 tasks (T053-T060)

**Total**: 60 tasks

**MVP Scope** (US1 + US2 only): 25 tasks (T001-T025)
**Full Feature Set**: 60 tasks (T001-T060)

---

## Notes

- All tasks follow strict checklist format: `- [ ] T### [P?] [Story?] Description with file path`
- [P] tasks = different files, no dependencies within phase
- [Story] label maps task to specific user story for traceability (US1-US5)
- Each user story is independently completable and testable
- No automated unit tests in MVP per spec NFR-019 (manual console testing only)
- Commit after each task or logical group (e.g., complete a handler function)
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

**Next Step**: Begin implementation with T001 and proceed sequentially through foundational tasks, then implement user stories in priority order (or in parallel with team).
