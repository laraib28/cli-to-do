# Implementation Plan: Command-Line Todo Application

**Branch**: `001-cli-todo-app` | **Date**: 2025-12-28 (Updated: 2025-12-29) | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-cli-todo-app/spec.md`
**Amendment**: Priority support added per Constitution v1.1.0 (intermediate feature)

---

## Priority Support Enhancement (2025-12-29)

**Amendment Type**: Intermediate-level feature addition (Constitution v1.1.0 compliant)
**Rationale**: Enhances user organizational capability while maintaining all core principles

### Amendment Summary

Adding task priority support (high/medium/low) to existing CLI todo application:
- **Priority Field**: String literal "high" | "medium" | "low" with default "medium"
- **Display**: Visual indicators `[H]`, `[M]`, `[L]` in task list
- **Input**: Priority prompt during add/update operations with validation
- **Validation**: Centralized validate_priority() function with case-insensitive normalization
- **Storage**: In-memory (priority field in Task dataclass)

### Files Modified for Priority Support

| File | Changes | Rationale |
|------|---------|-----------|
| `src/models.py` | Add `priority: str = "medium"` field to Task dataclass; Update `__str__()` to display priority indicator | Single field addition maintains simplicity |
| `src/todo_service.py` | Add `validate_priority()` helper; Update `add_task()` and `update_task()` signatures with priority parameter | Centralized validation (DRY principle) |
| `src/main.py` | Update `handle_add()` and `handle_update()` to prompt for priority; Update `handle_list()` header | Follows existing input/output patterns |

### Constitutional Compliance Verification (Priority Feature)

| Principle | Status | Evidence |
|-----------|--------|----------|
| **I. Spec-Driven Development** | ✅ PASS | research.md created; plan.md updated; tasks.md will follow |
| **II. Test-First Development** | ✅ PASS | Acceptance scenarios defined in research.md |
| **III. Clean Code & Simplicity** | ✅ PASS | Type hints, simple string field, minimal complexity |
| **IV. Modular Architecture** | ✅ PASS | Changes localized to models, service, main layers |
| **V. In-Memory Storage Only** | ✅ PASS | Priority stored as string in Task dataclass (no persistence) |

**Feature Tier**: Intermediate (explicitly allowed per Constitution v1.1.0 Section "Intermediate-Level Features")

**Design Artifacts Created**:
- ✅ `research.md` - Design decisions and technical approach
- ✅ `data-model.md` - Updated with priority field specification
- ✅ `contracts/cli-interface.md` - Updated with priority input/output contracts

---

## Summary

Build a command-line todo application in Python with 5 core features (add, list, update, delete, toggle completion) using in-memory storage only. The application follows a clean, modular architecture with strict separation of concerns: data models, business logic, and CLI interface. Technical approach uses Python 3.8+ standard library with dataclasses for the Task model, a TodoService class for business logic, and a menu-driven CLI loop for user interaction.

## Technical Context

**Language/Version**: Python 3.8+
**Primary Dependencies**: Python standard library only (dataclasses, typing, sys)
**Storage**: In-memory list of Task objects (no files, databases, or external systems)
**Testing**: Manual console testing (structure supports unit tests for future)
**Target Platform**: Cross-platform (Linux, macOS, Windows)
**Project Type**: Single CLI application
**Performance Goals**: < 100ms per operation, < 50MB memory for typical use (< 100 tasks)
**Constraints**: Zero external packages, no persistence, no advanced features (due dates, search, persistence, categories)
**Intermediate Features**: Task priorities (high/medium/low) - allowed per Constitution v1.1.0
**Scale/Scope**: Single-user session, < 1000 tasks expected

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Spec-Driven Development
- ✅ **PASS**: Following Agentic Dev Stack Workflow (Constitution → Spec → Plan → Tasks → Implementation)
- ✅ **PASS**: Spec complete at specs/001-cli-todo-app/spec.md with user stories, requirements, acceptance criteria
- ✅ **PASS**: Plan documented for traceability
- ✅ **PASS**: Tasks will be created next (tasks.md)

### Principle II: Test-First Development
- ✅ **PASS**: Acceptance scenarios defined in spec (20 scenarios, 4 per user story)
- ✅ **PASS**: Edge cases identified (7 scenarios)
- ⚠️ **NOTE**: Manual console testing for MVP (unit tests deferred per spec NFR-019)
- ✅ **PASS**: Test-driven approach: acceptance criteria → implementation

### Principle III: Clean Code & Simplicity
- ✅ **PASS**: PEP 8 enforced (SC-003)
- ✅ **PASS**: Type hints mandatory (NFR-007, all function signatures)
- ✅ **PASS**: Docstrings required (NFR-008, Google/NumPy style)
- ✅ **PASS**: Meaningful names (NFR-009)
- ✅ **PASS**: No global variables (NFR-010, class-based state)
- ✅ **PASS**: YAGNI principle (NFR-019, no advanced features)

### Principle IV: Modular Architecture
- ✅ **PASS**: Clear separation: models.py (data), todo_service.py (logic), main.py (UI)
- ✅ **PASS**: /src structure with proper package organization (__init__.py)
- ✅ **PASS**: Entry point: python src/main.py
- ✅ **PASS**: No external dependencies beyond stdlib (NFR-015)

### Principle V: In-Memory Storage Only
- ✅ **PASS**: List of Task objects in TodoService (FR-011)
- ✅ **PASS**: No persistence - tasks reset on exit (FR-012, NFR-018)
- ✅ **PASS**: State managed through class instances (TodoService)

**Constitution Compliance: ALL GATES PASSED ✅**

## Project Structure

### Documentation (this feature)

```text
specs/001-cli-todo-app/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file (in progress)
├── research.md          # Phase 0 output (next)
├── data-model.md        # Phase 1 output
├── contracts/           # Phase 1 output (CLI interface contracts)
│   └── cli-interface.md
├── quickstart.md        # Phase 1 output
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Empty package marker
├── models.py            # Task dataclass with toggle_complete() and __str__()
├── todo_service.py      # TodoService class: CRUD + toggle operations
└── main.py              # CLI loop, menu display, user input/output, entry point

tests/                   # Future: unit and integration tests (not in MVP)
├── test_models.py
├── test_todo_service.py
└── test_integration.py
```

**Structure Decision**: Single project structure selected. This is a standalone CLI application with no frontend/backend separation or mobile components. All source code lives in `src/` with clear module responsibilities. Tests directory prepared for future but not populated in MVP per NFR-019.

## Complexity Tracking

> No violations to justify - all constitution checks passed.

## High-Level Architecture

### Layered Architecture (Single-Responsibility Layers)

| Layer | Responsibility | File(s) | Key Decisions |
|-------|----------------|---------|---------------|
| **Data Model** | Task entity structure | src/models.py | Dataclass for clean, minimal boilerplate; fields: id, title, description, is_complete |
| **Business Logic** | CRUD + toggle operations | src/todo_service.py | Manages list[Task]; auto-increment IDs; minimal validation (title non-empty) |
| **Presentation** | User interaction, CLI | src/main.py | Menu loop; input validation; error messages; calls TodoService |
| **Entry Point** | Application startup | src/main.py | main() function; creates TodoService instance; infinite loop until exit |

### Component Responsibilities

#### Task (models.py)
- **Type**: Dataclass
- **Fields**:
  - `id: int` - Unique identifier (auto-generated, never reused)
  - `title: str` - Task title (required, non-empty)
  - `description: str` - Task description (optional, can be empty)
  - `is_complete: bool` - Completion status (default: False)
- **Methods**:
  - `toggle_complete() -> None` - Flip completion status
  - `__str__() -> str` - String representation for display
- **Design Decision**: Use `@dataclass` decorator for automatic __init__, __repr__, __eq__

#### TodoService (todo_service.py)
- **Type**: Class
- **State**:
  - `_tasks: list[Task]` - In-memory task storage
  - `_next_id: int` - ID counter (starts at 1, increments)
- **Methods**:
  - `add_task(title: str, description: str = "") -> Task` - Create and store new task
  - `get_all_tasks() -> list[Task]` - Return all tasks
  - `get_task_by_id(task_id: int) -> Task | None` - Find task by ID or return None
  - `update_task(task_id: int, title: str | None = None, description: str | None = None) -> bool` - Update task fields, return success
  - `delete_task(task_id: int) -> bool` - Remove task, return success
  - `toggle_complete(task_id: int) -> bool` - Toggle task status, return success
- **Design Decisions**:
  - List storage (not dict) - simple sequential access for small data volumes
  - Service never prints - returns values for CLI to display
  - Raises ValueError for business rule violations (e.g., empty title)
  - Boolean returns indicate operation success

#### CLI Interface (main.py)
- **Type**: Functions
- **Components**:
  - `display_menu() -> None` - Print menu options
  - `handle_add(service: TodoService) -> None` - Add task workflow
  - `handle_list(service: TodoService) -> None` - Display all tasks
  - `handle_update(service: TodoService) -> None` - Update task workflow
  - `handle_delete(service: TodoService) -> None` - Delete task workflow
  - `handle_toggle(service: TodoService) -> None` - Toggle completion workflow
  - `main() -> None` - Entry point, infinite loop, menu dispatch
- **Design Decisions**:
  - All input validation happens here (not in service layer)
  - try/except for int() conversions
  - Clear error messages for all invalid inputs
  - Python 3.10+ match-case for menu dispatch (fallback: if-elif for 3.8+)

## Data Structure Decisions

### Primary Storage
- **Structure**: `list[Task]` inside TodoService._tasks
- **Rationale**: Simple, sufficient for < 1000 tasks; no need for dict lookup overhead

### ID Generation
- **Mechanism**: Simple integer counter (TodoService._next_id)
- **Behavior**: Starts at 1, increments after each add, never reuses IDs after deletion
- **Rationale**: Simple, predictable, meets uniqueness requirement

### Task Lookup
- **Approach**: Linear search through list by ID
- **Rationale**: O(n) acceptable for small n (< 1000); simpler than maintaining dict

## Module Dependencies

```text
src/main.py
   ├── from src.models import Task
   └── from src.todo_service import TodoService

src/todo_service.py
   └── from src.models import Task

src/models.py
   ├── from dataclasses import dataclass
   └── from typing import Optional (Python 3.8-3.9) or built-in | (Python 3.10+)
```

**Dependency Flow**: models ← todo_service ← main (clean unidirectional dependency)

## Implementation Guidelines

### Type Hints
- Use everywhere: function signatures, class attributes
- Python 3.8-3.9: `from typing import Optional, List`
- Python 3.10+: use built-in `list[Task]`, `str | None`

### Docstrings
- Google-style for all public classes and methods
- Include: brief description, Args, Returns, Raises

### Error Handling
- CLI layer: validate all inputs, catch ValueError and other exceptions
- Service layer: raise ValueError for business rule violations
- Never crash on invalid input

### Input Validation (CLI Layer Only)
- Non-empty title when adding/updating
- Integer IDs (catch ValueError from int())
- Valid menu choices (0-5)
- Task existence before update/delete/toggle

### Code Style
- PEP 8 strict compliance
- Meaningful names (no single letters except loop counters)
- Max function complexity: keep functions focused (< 15 lines ideal)
- No global variables

## Error & Edge Cases Handling

| Scenario | Layer | Handling Strategy |
|----------|-------|-------------------|
| Empty title on add | CLI | Display "Error: Title cannot be empty", re-prompt |
| Empty title on update | CLI | Display error, re-prompt or allow skipping field |
| Non-integer ID input | CLI | Catch ValueError, display "Error: Please enter a valid task ID", return to menu |
| ID not found (update/delete/toggle) | Service | Return False; CLI displays "Error: Task ID {id} not found" |
| Empty task list on view | CLI | Display "No tasks yet" message |
| Invalid menu choice | CLI | Display "Invalid choice, please select 0-5", re-display menu |
| Empty description | Both | Allowed - description is optional |
| Very long inputs (1000+ chars) | Service | Accept and store; CLI truncates display if needed |

## Output Formatting

### Task List Display

**Recommended Format** (table-like with alignment):

```
ID   Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [ ]      Buy groceries          Milk, bread, eggs
2    [x]      Call mom
3    [ ]      Finish hackathon       Complete all 5 features
```

**Implementation Details**:
- Status: `[ ]` for incomplete, `[x]` for complete
- Title: Left-aligned, max 25 chars (truncate with "...")
- Description: Left-aligned, max 30 chars (truncate with "...")
- Use f-strings for formatting: `f"{task.id:<4} {status:<8} {title:<25} {desc:<30}"`

### Menu Display

```
=== Todo Application ===
1. Add new task
2. List all tasks
3. Update task
4. Delete task
5. Toggle complete/incomplete
0. Exit

Enter choice:
```

### Success/Error Messages
- Success: `✓ Task {id} {action} successfully!` (e.g., "✓ Task 1 added successfully!")
- Error: `✗ Error: {message}` (e.g., "✗ Error: Task ID 999 not found")

## Phase 0: Research Requirements

**Status**: Not needed - all technical decisions clear from spec and user-provided plan.

**Rationale**:
- No NEEDS CLARIFICATION items in Technical Context
- Standard Python patterns for dataclass, CLI, in-memory storage
- No external dependencies to research
- User-provided plan resolves all architecture questions

**Decision**: Skip Phase 0 research.md generation, proceed directly to Phase 1.

## Phase 1: Design Artifacts

### Phase 1a: Data Model (data-model.md)

**Entity**: Task

| Field | Type | Constraints | Default | Description |
|-------|------|-------------|---------|-------------|
| id | int | Unique, > 0, never reused | Auto-generated | Task identifier |
| title | str | Non-empty, required | N/A | Task title |
| description | str | Optional, can be empty | "" | Task details |
| is_complete | bool | N/A | False | Completion status |

**State Transitions**: incomplete ↔ complete (via toggle_complete())

**Validation Rules**:
- Title must not be empty string (enforced at CLI layer before service call)
- ID assigned by service, never set by user

### Phase 1b: Contracts (contracts/cli-interface.md)

CLI is the interface - no REST/GraphQL APIs. Contract defines user interactions:

**Menu Options**:
1. Add Task → prompt title, description → success/error message
2. List Tasks → display all tasks or "No tasks yet"
3. Update Task → prompt ID, new title/description → success/error message
4. Delete Task → prompt ID → success/error message
5. Toggle Complete → prompt ID → success/error message
0. Exit → terminate application

**Input/Output Contracts**: See quickstart.md for detailed examples

### Phase 1c: Quickstart (quickstart.md)

**Setup**:
```bash
# No dependencies to install - Python 3.8+ standard library only
python --version  # Verify Python 3.8+
```

**Run**:
```bash
python src/main.py
```

**Example Session**: See spec.md "Example User Journey" section

## Phase 2: Task Breakdown

**Out of Scope for /sp.plan** - will be generated by /sp.tasks command.

Expected task structure:
1. Setup: Create project structure, __init__.py
2. T001: Implement Task dataclass in models.py
3. T002: Implement TodoService class with add_task
4. T003: Implement get_all_tasks, get_task_by_id
5. T004: Implement update_task, delete_task, toggle_complete
6. T005: Implement CLI display_menu function
7. T006: Implement handle_add function
8. T007: Implement handle_list function
9. T008: Implement handle_update function
10. T009: Implement handle_delete function
11. T010: Implement handle_toggle function
12. T011: Implement main() function with menu loop
13. T012: Manual testing of all 5 features with edge cases

## Risk Analysis

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Type hint compatibility (3.8 vs 3.10+) | Medium | Low | Use `from typing import Optional` for 3.8 compatibility |
| PEP 8 linting failures | Low | Low | Use pylint/flake8 during development |
| Missing edge case handling | Medium | Medium | Comprehensive acceptance scenarios in spec; systematic testing |
| ID collision after deletion | Low | Low | Never reuse IDs - use incrementing counter |
| Poor display formatting on long text | Low | Low | Truncate with "..." at defined character limits |

## Next Steps

1. ✅ **Phase 0**: Skipped (no research needed)
2. → **Phase 1**: Generate design artifacts:
   - data-model.md (completed inline above)
   - contracts/cli-interface.md (completed inline above)
   - quickstart.md (completed inline above)
3. → **Update agent context**: Run update-agent-context.sh
4. → **Re-validate Constitution Check**: All gates still pass ✅
5. → **Phase 2**: Run /sp.tasks to generate tasks.md

## Architectural Decision Records (ADR)

No ADRs required for this plan. All decisions are straightforward applications of standard patterns:
- Dataclass for Task: standard Python practice for data containers
- List storage: appropriate for small-scale in-memory data
- Layered architecture: textbook separation of concerns
- No external dependencies: constitutional requirement

If user requests ADR documentation, consider:
- "ADR-001: Choice of Dataclass vs Named Tuple for Task Model"
- "ADR-002: List vs Dictionary for Task Storage"
- "ADR-003: CLI Input Validation Strategy"

## Post-Phase 1 Constitution Check

Re-evaluating all principles after design phase:

### Principle I: Spec-Driven Development ✅
- Plan complete with architecture, design artifacts, task preview
- Traceability maintained: spec → plan → (next: tasks)

### Principle II: Test-First Development ✅
- Acceptance scenarios ready for validation during implementation
- Structure supports unit tests (tests/ directory planned)

### Principle III: Clean Code & Simplicity ✅
- Design enforces PEP 8, type hints, docstrings
- YAGNI: no unnecessary abstractions or features

### Principle IV: Modular Architecture ✅
- Clear separation: models.py, todo_service.py, main.py
- Unidirectional dependencies: models ← service ← main

### Principle V: In-Memory Storage Only ✅
- Design uses list[Task] in TodoService
- No persistence mechanisms in architecture

**Final Constitution Compliance: ALL GATES PASS ✅**

---

**Plan Status**: COMPLETE
**Branch**: 001-cli-todo-app
**Artifacts Generated**:
- ✅ plan.md (this file)
- ✅ data-model.md (inline)
- ✅ contracts/cli-interface.md (inline)
- ✅ quickstart.md (inline)

**Ready for**: /sp.tasks command to generate tasks.md
