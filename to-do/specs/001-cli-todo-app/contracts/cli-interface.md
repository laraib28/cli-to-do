# CLI Interface Contract: Command-Line Todo Application

**Feature**: cli-todo-app
**Date**: 2025-12-28 (Updated: 2025-12-29 for priority support)
**Interface Type**: Command-Line Interface (text-based menu)
**Amendment**: Priority support added per Constitution v1.1.0 (intermediate feature)

## Overview

This document defines the user interface contract for the todo application CLI. Since this is a terminal application (not a REST API), the "contract" specifies exact input/output behavior, menu options, prompts, messages, and error handling.

## Menu Interface

### Main Menu

**Display Format**:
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

**Input Contract**:
- **Expected**: Single character or integer from set {0, 1, 2, 3, 4, 5}
- **Validation**: If input not in set, display error and re-prompt
- **Error Message**: `"Invalid choice. Please enter a number from 0-5."`

**Output Contract**:
- Choice 1 → Execute Add Task flow
- Choice 2 → Execute List Tasks flow
- Choice 3 → Execute Update Task flow
- Choice 4 → Execute Delete Task flow
- Choice 5 → Execute Toggle Completion flow
- Choice 0 → Exit application with "Goodbye!" message

## Operation Contracts

### 1. Add New Task

**Flow**:
```
Enter choice: 1

Title: {user_input}
Description (optional): {user_input}
Priority (high/medium/low, default: medium): {user_input}

[Success or Error Message]
```

**Input Contracts**:

| Field | Type | Required | Validation | Error Message |
|-------|------|----------|------------|---------------|
| Title | string | Yes | Non-empty string | "Error: Title cannot be empty. Please enter a title." |
| Description | string | No | Any string (can be empty) | N/A |
| Priority | string | No | Must be "high", "medium", or "low" (case-insensitive); empty defaults to "medium" | "✗ Error: Invalid priority '{input}'. Must be high, medium, or low." |

**Output Contracts**:

| Condition | Output Message |
|-----------|----------------|
| Success | `"✓ Task {id} added successfully!"` |
| Empty title | `"✗ Error: Title cannot be empty. Please enter a title."` → Re-prompt for title |
| Invalid priority | `"✗ Error: Invalid priority '{input}'. Must be high, medium, or low."` → Re-prompt for priority |

**Example Success with Explicit Priority**:
```
Title: Buy milk
Description (optional): Whole milk, 2 liters
Priority (high/medium/low, default: medium): high

✓ Task 1 added successfully!
```

**Example Success with Default Priority**:
```
Title: Call dentist
Description (optional):
Priority (high/medium/low, default: medium):

✓ Task 2 added successfully!
```

**Example Error - Empty Title**:
```
Title:
✗ Error: Title cannot be empty. Please enter a title.
Title: Buy milk
Description (optional):
Priority (high/medium/low, default: medium):

✓ Task 1 added successfully!
```

**Example Error - Invalid Priority**:
```
Title: Complete report
Description (optional): Q4 financial summary
Priority (high/medium/low, default: medium): urgent
✗ Error: Invalid priority 'urgent'. Must be high, medium, or low.
Priority (high/medium/low, default: medium): high

✓ Task 1 added successfully!
```

### 2. List All Tasks

**Flow**:
```
Enter choice: 2

[Task List or Empty Message]
```

**Input Contracts**: None (no user input required)

**Output Contracts**:

**Case 1: Tasks Exist**
```
ID   Priority Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [M]      [ ]      Buy groceries          Milk, bread, eggs
2    [H]      [x]      Call mom
3    [L]      [ ]      Finish hackathon       Complete all 5 features
```

**Format Specification**:
- Header row with column labels including "Priority"
- Separator line (dash characters)
- One row per task
- Columns: ID (4 chars), Priority (8 chars), Status (8 chars), Title (25 chars), Description (30 chars)
- Priority: `[H]` for high, `[M]` for medium, `[L]` for low
- Status: `[ ]` for incomplete, `[x]` for complete
- Text truncation: append "..." if title/description exceeds column width

**Case 2: No Tasks**
```
No tasks yet. Add a task to get started!
```

### 3. Update Task

**Flow**:
```
Enter choice: 3

Task ID: {user_input}
New title (press Enter to keep current): {user_input}
New description (press Enter to keep current): {user_input}
New priority (high/medium/low, press Enter to keep current): {user_input}

[Success or Error Message]
```

**Input Contracts**:

| Field | Type | Required | Validation | Error Message |
|-------|------|----------|------------|---------------|
| Task ID | integer | Yes | Must be valid existing task ID | "✗ Error: Task ID {id} not found." |
| New title | string | No | If provided, must not be empty | "✗ Error: Title cannot be empty." |
| New description | string | No | Any string | N/A |
| New priority | string | No | If provided, must be "high", "medium", or "low" (case-insensitive) | "✗ Error: Invalid priority '{input}'. Must be high, medium, or low." |

**Output Contracts**:

| Condition | Output Message |
|-----------|----------------|
| Success (any field updated) | `"✓ Task {id} updated successfully!"` |
| Success (nothing updated) | `"Task {id} unchanged."` |
| Invalid ID | `"✗ Error: Task ID {id} not found."` |
| Invalid ID type (non-integer) | `"✗ Error: Please enter a valid task ID (integer)."` |
| Empty new title (when provided) | `"✗ Error: Title cannot be empty."` → Re-prompt |
| Invalid new priority (when provided) | `"✗ Error: Invalid priority '{input}'. Must be high, medium, or low."` → Re-prompt |

**Example Success - Update Title and Priority**:
```
Task ID: 1
New title (press Enter to keep current): Buy almond milk
New description (press Enter to keep current):
New priority (high/medium/low, press Enter to keep current): low

✓ Task 1 updated successfully!
```

**Example Success - Update Priority Only**:
```
Task ID: 2
New title (press Enter to keep current):
New description (press Enter to keep current):
New priority (high/medium/low, press Enter to keep current): high

✓ Task 2 updated successfully!
```

**Example Error - Invalid ID**:
```
Task ID: 999

✗ Error: Task ID 999 not found.
```

**Example Error - Invalid Priority**:
```
Task ID: 1
New title (press Enter to keep current):
New description (press Enter to keep current):
New priority (high/medium/low, press Enter to keep current): urgent
✗ Error: Invalid priority 'urgent'. Must be high, medium, or low.
New priority (high/medium/low, press Enter to keep current): high

✓ Task 1 updated successfully!
```

### 4. Delete Task

**Flow**:
```
Enter choice: 4

Task ID: {user_input}

[Success or Error Message]
```

**Input Contracts**:

| Field | Type | Required | Validation | Error Message |
|-------|------|----------|------------|---------------|
| Task ID | integer | Yes | Must be valid existing task ID | "✗ Error: Task ID {id} not found." |

**Output Contracts**:

| Condition | Output Message |
|-----------|----------------|
| Success | `"✓ Task {id} deleted successfully!"` |
| Invalid ID | `"✗ Error: Task ID {id} not found."` |
| Invalid ID type (non-integer) | `"✗ Error: Please enter a valid task ID (integer)."` |

**Example Success**:
```
Task ID: 2

✓ Task 2 deleted successfully!
```

**Example Error**:
```
Task ID: abc

✗ Error: Please enter a valid task ID (integer).
```

### 5. Toggle Complete/Incomplete

**Flow**:
```
Enter choice: 5

Task ID: {user_input}

[Success or Error Message]
```

**Input Contracts**:

| Field | Type | Required | Validation | Error Message |
|-------|------|----------|------------|---------------|
| Task ID | integer | Yes | Must be valid existing task ID | "✗ Error: Task ID {id} not found." |

**Output Contracts**:

| Condition | Output Message |
|-----------|----------------|
| Success (False → True) | `"✓ Task {id} marked as COMPLETE."` |
| Success (True → False) | `"✓ Task {id} marked as INCOMPLETE."` |
| Invalid ID | `"✗ Error: Task ID {id} not found."` |
| Invalid ID type (non-integer) | `"✗ Error: Please enter a valid task ID (integer)."` |

**Example Success (marking complete)**:
```
Task ID: 1

✓ Task 1 marked as COMPLETE.
```

**Example Success (marking incomplete)**:
```
Task ID: 1

✓ Task 1 marked as INCOMPLETE.
```

### 0. Exit

**Flow**:
```
Enter choice: 0

Goodbye!
```

**Input Contracts**: None (choice 0 triggers exit)

**Output Contracts**:
- Display: `"Goodbye!"`
- Behavior: Terminate application (sys.exit(0) or return from main loop)

## Error Handling Contracts

### Global Error Handling

| Error Type | Detection | Recovery | User Message |
|------------|-----------|----------|--------------|
| Invalid menu choice | Input not in {0,1,2,3,4,5} | Re-display menu | "Invalid choice. Please enter a number from 0-5." |
| Non-integer ID | ValueError on int() cast | Return to menu | "✗ Error: Please enter a valid task ID (integer)." |
| Task not found | Service returns None or False | Return to menu | "✗ Error: Task ID {id} not found." |
| Empty title | title.strip() == "" | Re-prompt for title | "✗ Error: Title cannot be empty. Please enter a title." |
| Unexpected exception | try/except in main loop | Display error, continue | "✗ An unexpected error occurred. Please try again." |

### Edge Case Contracts

| Edge Case | Expected Behavior | Output |
|-----------|-------------------|--------|
| Empty task list + List | Display "no tasks" message | "No tasks yet. Add a task to get started!" |
| Empty task list + Update | Display error | "✗ Error: Task ID {id} not found." |
| Empty task list + Delete | Display error | "✗ Error: Task ID {id} not found." |
| Empty task list + Toggle | Display error | "✗ Error: Task ID {id} not found." |
| ID gaps after deletion (1, 3, 5) | Lookup works normally | IDs preserved as-is (no renumbering) |
| Very long title (100+ chars) | Accept, truncate in display | Title stored fully, displayed as "This is a very long ti..." (25 chars) |
| Very long description (200+ chars) | Accept, truncate in display | Description stored fully, displayed truncated (30 chars) |
| Pressing Enter on optional description | Accept as empty string | Description = "" |
| Pressing Enter on "new title" during update | Keep existing title | No change to title field |

## UI Consistency Rules

1. **Prompts**: All prompts end with colon and space (e.g., `"Title: "`)
2. **Success messages**: Start with `"✓ "` (checkmark symbol)
3. **Error messages**: Start with `"✗ Error: "` (X symbol)
4. **Menu separator**: `"=== ... ==="` format for section headers
5. **Return to menu**: After every operation, automatically re-display main menu
6. **No confirmation prompts**: Delete/toggle operations execute immediately (no "Are you sure?")

## Input Validation Strategy

**Validation Layers**:

1. **Type Validation** (CLI layer):
   - Integer IDs: `try: int(input) except ValueError: error`
   - String inputs: Always valid (accept any string)

2. **Business Rule Validation** (CLI layer before service call):
   - Non-empty title: `if title.strip() == "": error`

3. **Existence Validation** (Service layer response):
   - Task ID exists: Service returns None/False → CLI displays error

**Never Crash**: All ValueError, KeyError, and other exceptions caught at CLI layer.

## Return Values from Service Layer

The CLI depends on these return signatures from TodoService:

| Method | Return Type | Success Value | Failure Value |
|--------|-------------|---------------|---------------|
| add_task() | Task | Task instance | Raises ValueError if title empty |
| get_all_tasks() | list[Task] | List (may be empty) | N/A (always succeeds) |
| get_task_by_id() | Task \| None | Task instance | None |
| update_task() | bool | True | False (ID not found) |
| delete_task() | bool | True | False (ID not found) |
| toggle_complete() | bool | True | False (ID not found) |

**CLI Interpretation**:
- `True` → Display success message
- `False` → Display "Task ID not found" error
- `None` → Display "Task ID not found" error
- `ValueError` → Catch and display error message from exception
- Task instance → Use for display

## Acceptance Test Scenarios (from spec.md)

These CLI contracts enable testing of all 20 acceptance scenarios defined in spec.md:

- **US1**: 4 scenarios (add with description, add without description, empty title error, menu return)
- **US2**: 4 scenarios (display mixed status, empty list, truncate long text, menu return)
- **US3**: 4 scenarios (toggle incomplete→complete, toggle complete→incomplete, invalid ID, invalid input type)
- **US4**: 4 scenarios (update title only, update description only, invalid ID, empty title error)
- **US5**: 4 scenarios (delete middle task, delete last task, invalid ID, invalid input type)

Each acceptance scenario maps directly to input/output contracts defined above.

## Example Complete Session

```
=== Todo Application ===
1. Add new task
2. List all tasks
3. Update task
4. Delete task
5. Toggle complete/incomplete
0. Exit

Enter choice: 1

Title: Buy milk
Description (optional): Whole milk, 2 liters

✓ Task 1 added successfully!

=== Todo Application ===
[menu repeats...]

Enter choice: 2

ID   Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [ ]      Buy milk               Whole milk, 2 liters

=== Todo Application ===
[menu repeats...]

Enter choice: 5

Task ID: 1

✓ Task 1 marked as COMPLETE.

=== Todo Application ===
[menu repeats...]

Enter choice: 2

ID   Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [x]      Buy milk               Whole milk, 2 liters

=== Todo Application ===
[menu repeats...]

Enter choice: 0

Goodbye!
```

---

**Contract Status**: FINAL
**Compliance**: All operations defined with precise input/output contracts, error handling, and edge case behavior.
**Ready for**: Implementation in src/main.py
