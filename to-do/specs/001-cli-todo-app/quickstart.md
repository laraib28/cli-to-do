# Quickstart Guide: Command-Line Todo Application

**Feature**: cli-todo-app
**Date**: 2025-12-28
**Target Users**: Developers, hackathon judges, QA testers

## Prerequisites

**Required**:
- Python 3.8 or higher

**Verification**:
```bash
python --version
# Expected output: Python 3.8.x or higher (3.10+ recommended)
```

**Dependencies**: None - uses Python standard library only

## Installation

No installation required! This application has zero external dependencies.

```bash
# Clone the repository (or navigate to project directory)
cd /path/to/cli-todo-agentic

# Verify project structure
ls src/
# Expected output: __init__.py  models.py  todo_service.py  main.py
```

## Running the Application

```bash
python src/main.py
```

**Expected Output**:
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

## Quick Tutorial (5 Features in 5 Minutes)

### Feature 1: Add a Task

```
Enter choice: 1

Title: Buy groceries
Description (optional): Milk, bread, eggs

✓ Task 1 added successfully!
```

**What happened**: Task created with ID 1, title "Buy groceries", description "Milk, bread, eggs", status incomplete.

### Feature 2: List All Tasks

```
Enter choice: 2

ID   Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [ ]      Buy groceries          Milk, bread, eggs
```

**What happened**: All tasks displayed in table format. `[ ]` means incomplete.

### Feature 3: Mark Task Complete

```
Enter choice: 5

Task ID: 1

✓ Task 1 marked as COMPLETE.
```

**Verify**:
```
Enter choice: 2

ID   Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [x]      Buy groceries          Milk, bread, eggs
```

**What happened**: Task 1 toggled to complete. `[x]` means complete.

### Feature 4: Update a Task

```
Enter choice: 3

Task ID: 1
New title (press Enter to keep current): Buy organic groceries
New description (press Enter to keep current): Whole milk, whole grain bread, free range eggs

✓ Task 1 updated successfully!
```

**Verify**:
```
Enter choice: 2

ID   Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [x]      Buy organic groceries  Whole milk, whole grain brea...
```

**What happened**: Task 1 title and description updated. Status (complete) preserved. Long description truncated with "...".

### Feature 5: Delete a Task

```
Enter choice: 4

Task ID: 1

✓ Task 1 deleted successfully!
```

**Verify**:
```
Enter choice: 2

No tasks yet. Add a task to get started!
```

**What happened**: Task 1 removed. Task list now empty.

### Exit

```
Enter choice: 0

Goodbye!
```

**What happened**: Application terminated. All tasks lost (in-memory only, no persistence).

## Common Workflows

### Workflow 1: Daily Todo List

```bash
# Start app
python src/main.py

# Add morning tasks
1 → Title: Morning workout → Description: 30 min cardio
1 → Title: Check emails → Description: Inbox zero
1 → Title: Team standup → Description: 9:30 AM

# View list
2

# Mark tasks complete as you go
5 → Task ID: 1  # Completed workout
5 → Task ID: 3  # Completed standup

# Update a task
3 → Task ID: 2 → New title: Check and respond to emails

# View updated list
2

# Exit when done
0
```

### Workflow 2: Testing Edge Cases

```bash
# Test empty title
1 → Title: [press Enter]
# Expected: "✗ Error: Title cannot be empty. Please enter a title."

# Test invalid menu choice
Enter choice: 99
# Expected: "Invalid choice. Please enter a number from 0-5."

# Test invalid ID type
5 → Task ID: abc
# Expected: "✗ Error: Please enter a valid task ID (integer)."

# Test non-existent ID
4 → Task ID: 999
# Expected: "✗ Error: Task ID 999 not found."

# Test empty description (valid)
1 → Title: Call dentist → Description: [press Enter]
# Expected: "✓ Task 1 added successfully!" (empty description is allowed)
```

## Troubleshooting

### Problem: "python: command not found"

**Solution**: Try `python3` instead:
```bash
python3 src/main.py
```

### Problem: "ModuleNotFoundError: No module named 'src'"

**Solution**: Ensure you're running from project root (directory containing `src/`):
```bash
pwd  # Should end with /cli-todo-agentic or similar
ls   # Should show: src/  specs/  constitution.md  README.md
python src/main.py
```

### Problem: "Python version too old"

**Solution**: Install Python 3.8+:
```bash
# Ubuntu/Debian
sudo apt update && sudo apt install python3.10

# macOS (Homebrew)
brew install python@3.10

# Windows
# Download from https://www.python.org/downloads/
```

### Problem: Tasks disappear after exiting

**Expected Behavior**: This is intentional! Tasks are stored in memory only and reset when the application exits. This is per the project constitution (Principle V: In-Memory Storage Only).

## Feature Verification Checklist

Use this checklist to verify all features work correctly:

- [ ] **Add Task**: Can create task with title and description
- [ ] **Add Task**: Can create task with title only (empty description)
- [ ] **Add Task**: Empty title shows error and re-prompts
- [ ] **List Tasks**: Displays all tasks in table format
- [ ] **List Tasks**: Shows "No tasks yet" message when empty
- [ ] **List Tasks**: Truncates long titles/descriptions with "..."
- [ ] **Update Task**: Can update title only
- [ ] **Update Task**: Can update description only
- [ ] **Update Task**: Can update both title and description
- [ ] **Update Task**: Pressing Enter keeps current value
- [ ] **Update Task**: Invalid ID shows error
- [ ] **Update Task**: Empty new title shows error
- [ ] **Delete Task**: Removes task successfully
- [ ] **Delete Task**: Invalid ID shows error
- [ ] **Delete Task**: Non-integer ID shows error
- [ ] **Toggle Complete**: Marks incomplete task as complete
- [ ] **Toggle Complete**: Marks complete task as incomplete
- [ ] **Toggle Complete**: Invalid ID shows error
- [ ] **Menu**: Invalid choice shows error and re-prompts
- [ ] **Exit**: Application terminates with "Goodbye!" message
- [ ] **Exit**: Tasks are lost after restart (expected)

## Performance Verification

**Test Large Dataset**:
```bash
# Add 50 tasks quickly (copy-paste titles)
1 → Title: Task 1 → Description: Test
1 → Title: Task 2 → Description: Test
# ... (repeat 50 times)

# List all tasks (should be instant)
2

# Toggle task 25 (should be instant)
5 → Task ID: 25

# Delete task 10 (should be instant)
4 → Task ID: 10
```

**Expected Performance**: All operations < 100ms even with 100+ tasks.

## Example Session Output

```
$ python src/main.py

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
1. Add new task
2. List all tasks
3. Update task
4. Delete task
5. Toggle complete/incomplete
0. Exit

Enter choice: 1

Title: Call dentist
Description (optional):

✓ Task 2 added successfully!

=== Todo Application ===
1. Add new task
2. List all tasks
3. Update task
4. Delete task
5. Toggle complete/incomplete
0. Exit

Enter choice: 2

ID   Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [ ]      Buy milk               Whole milk, 2 liters
2    [ ]      Call dentist

=== Todo Application ===
1. Add new task
2. List all tasks
3. Update task
4. Delete task
5. Toggle complete/incomplete
0. Exit

Enter choice: 5

Task ID: 1

✓ Task 1 marked as COMPLETE.

=== Todo Application ===
1. Add new task
2. List all tasks
3. Update task
4. Delete task
5. Toggle complete/incomplete
0. Exit

Enter choice: 2

ID   Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [x]      Buy milk               Whole milk, 2 liters
2    [ ]      Call dentist

=== Todo Application ===
1. Add new task
2. List all tasks
3. Update task
4. Delete task
5. Toggle complete/incomplete
0. Exit

Enter choice: 0

Goodbye!
```

## Next Steps

After verifying basic functionality:

1. **Review code**: Examine `src/models.py`, `src/todo_service.py`, `src/main.py` for clean code principles
2. **Test edge cases**: Use verification checklist above
3. **Read documentation**: See `specs/001-cli-todo-app/spec.md` for full requirements
4. **Check traceability**: Review `specs_history/` for development workflow
5. **Explore architecture**: See `specs/001-cli-todo-app/plan.md` for design decisions

## Support

**Questions or issues?**
1. Check `README.md` in project root
2. Review `specs/001-cli-todo-app/spec.md` for detailed requirements
3. See `CLAUDE.md` for AI generation prompts and development history

**Constitution**: This application strictly follows the principles defined in `constitution.md`:
- Spec-driven development
- Test-first approach
- Clean code & simplicity
- Modular architecture
- In-memory storage only

---

**Status**: Ready for use
**Last Updated**: 2025-12-28
**Compatibility**: Python 3.8+, all platforms
