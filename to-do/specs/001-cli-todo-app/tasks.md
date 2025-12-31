# Task Breakdown: Priority Support Enhancement

**Feature**: cli-todo-app (Priority Support)
**Branch**: 001-cli-todo-app
**Date**: 2025-12-29
**Input**: User request to add priority support (high/medium/low) to existing CLI todo app
**Status**: Ready for implementation

---

## Task Summary

**Total Tasks**: 15
**Estimated LOC Impact**: ~60 lines (~20% of existing codebase)
**Implementation Time**: Single session (all tasks atomic and implementable)
**Parallel Opportunities**: 3 tasks can run in parallel (models, service helper, main header update)

---

## User Story: Priority Support (US-PRIORITY)

**Story**: As a user, I want to assign priority levels (high/medium/low) to tasks so I can organize by importance

**Independent Test Criteria**:
- Add task with explicit priority "high" → verify list shows `[H]` indicator
- Add task with no priority input (press Enter) → verify defaults to `[M]` indicator
- Update task priority from "medium" to "low" → verify list shows `[L]` indicator
- Attempt to add task with invalid priority "urgent" → verify error message and re-prompt
- Add task with case-insensitive priority "HIGH" → verify normalized to "high" and displays `[H]`

**Value Delivery**: User can now organize tasks by priority without persistence or advanced features (constitutional compliance)

---

## Implementation Strategy

**Approach**: Incremental enhancement to existing working application
- Phase 1: Core model changes (Task dataclass)
- Phase 2: Service layer (validation + CRUD updates)
- Phase 3: CLI layer (input/output updates)
- Phase 4: Validation and polish

**MVP Scope**: All tasks required (feature is small and cohesive)

**Dependencies**: None (enhancement to existing complete application)

---

## Phase 1: Model Layer (Priority Field)

**Goal**: Add priority field to Task dataclass with display logic

### Tasks

- [ ] T001 [P] [US-PRIORITY] Add priority field to Task dataclass in src/models.py (add `priority: str = "medium"` after description field)
- [ ] T002 [US-PRIORITY] Update Task dataclass docstring in src/models.py (add priority attribute documentation)
- [ ] T003 [US-PRIORITY] Update Task.__str__() method in src/models.py (add priority_map dict and priority_display logic before title truncation, update format string to include priority column)

**Phase Output**: Task model supports priority field with default value and display formatting

**Acceptance**:
```python
# Test in Python REPL
from src.models import Task
t = Task(id=1, title="Test", description="Desc")
assert t.priority == "medium"  # Default value
t_high = Task(id=2, title="Test2", description="", priority="high")
print(t_high)  # Should show "[H]" indicator
```

---

## Phase 2: Service Layer (Validation + CRUD)

**Goal**: Add priority validation and update service methods

### Tasks

- [ ] T004 [P] [US-PRIORITY] Add validate_priority() helper function in src/todo_service.py (after imports, before TodoService class)
- [ ] T005 [US-PRIORITY] Update TodoService.add_task() signature in src/todo_service.py (add priority parameter with default "medium", add validation call before Task creation)
- [ ] T006 [US-PRIORITY] Update TodoService.add_task() docstring in src/todo_service.py (document priority parameter, add Raises section for ValueError)
- [ ] T007 [US-PRIORITY] Update TodoService.update_task() signature in src/todo_service.py (add priority parameter with Optional[str] = None)
- [ ] T008 [US-PRIORITY] Add priority update logic in TodoService.update_task() in src/todo_service.py (after description update block, before return True)
- [ ] T009 [US-PRIORITY] Update TodoService.update_task() docstring in src/todo_service.py (document priority parameter)

**Phase Output**: Service layer validates priority and supports priority in add/update operations

**Acceptance**:
```python
# Test priority validation
from src.todo_service import TodoService
service = TodoService()
task = service.add_task("Test", "Desc", "high")
assert task.priority == "high"

# Test case-insensitive
task2 = service.add_task("Test2", "", "LOW")
assert task2.priority == "low"

# Test validation error
try:
    service.add_task("Test3", "", "urgent")
    assert False, "Should raise ValueError"
except ValueError as e:
    assert "Invalid priority" in str(e)
```

---

## Phase 3: CLI Layer (Input/Output)

**Goal**: Update CLI handlers to prompt for priority and display priority column

### Tasks

- [ ] T010 [US-PRIORITY] Update handle_add() in src/main.py (add priority input prompt after description, add validation loop with error handling)
- [ ] T011 [US-PRIORITY] Update handle_add() to pass priority to service in src/main.py (add priority argument to add_task() call)
- [ ] T012 [P] [US-PRIORITY] Update handle_list() table header in src/main.py (change "ID   Status   Title" to "ID   Priority Status   Title", update separator line)
- [ ] T013 [US-PRIORITY] Update handle_update() in src/main.py (add priority input prompt after description prompt, add validation loop)
- [ ] T014 [US-PRIORITY] Update handle_update() to pass priority to service in src/main.py (add priority argument to update_task() call)

**Phase Output**: CLI prompts for priority during add/update and displays priority in list

**Acceptance**: Manual console testing
```bash
$ python src/main.py
# Test 1: Add with explicit priority
Enter choice: 1
Title: Buy milk
Description (optional): Whole milk
Priority (high/medium/low, default: medium): high
✓ Task 1 added successfully!

# Test 2: List with priority column
Enter choice: 2
ID   Priority Status   Title                  Description
───────────────────────────────────────────────────────────────────
1    [H]      [ ]      Buy milk               Whole milk

# Test 3: Add with default priority
Enter choice: 1
Title: Call dentist
Description (optional):
Priority (high/medium/low, default: medium):
✓ Task 2 added successfully!

# Test 4: Update priority
Enter choice: 3
Task ID: 1
New title (press Enter to keep current):
New description (press Enter to keep current):
New priority (high/medium/low, press Enter to keep current): low
✓ Task 1 updated successfully!

# Test 5: Invalid priority
Enter choice: 1
Title: Complete report
Description (optional):
Priority (high/medium/low, default: medium): urgent
✗ Error: Invalid priority 'urgent'. Must be high, medium, or low.
Priority (high/medium/low, default: medium): high
✓ Task 3 added successfully!

# Test 6: Case-insensitive
Enter choice: 1
Title: Review code
Description (optional):
Priority (high/medium/low, default: medium): HIGH
✓ Task 4 added successfully!
```

---

## Phase 4: Validation & Polish

**Goal**: Verify all edge cases and ensure code quality

### Tasks

- [ ] T015 [US-PRIORITY] Verify all edge cases in console testing (empty priority defaults to medium, case variations normalize, invalid priority re-prompts, update preserves priority when not changed, long task list displays correctly)

**Phase Output**: All acceptance criteria met, edge cases handled, code is clean and documented

**Acceptance**: All 5 independent test criteria from story passed

---

## Dependency Graph

```
Phase 1 (Model Layer)
├─ T001 (priority field) [FOUNDATION]
├─ T002 (docstring)
└─ T003 (display logic)
    ↓
Phase 2 (Service Layer)
├─ T004 (validate_priority) [PARALLEL with T001-T003]
├─ T005 (add_task signature)
├─ T006 (add_task docstring)
├─ T007 (update_task signature)
├─ T008 (update_task logic)
└─ T009 (update_task docstring)
    ↓
Phase 3 (CLI Layer)
├─ T010 (handle_add prompt)
├─ T011 (handle_add call)
├─ T012 (handle_list header) [PARALLEL with T010-T011, T013-T014]
├─ T013 (handle_update prompt)
└─ T014 (handle_update call)
    ↓
Phase 4 (Validation)
└─ T015 (edge case testing)
```

**Critical Path**: T001 → T003 → T005 → T010 → T011 → T015 (6 tasks blocking)

**Parallel Opportunities**:
- T001-T003 can run in parallel with T004 (different concerns)
- T012 can run in parallel with T010-T011 and T013-T014 (independent display change)

---

## Parallel Execution Examples

**Parallel Set 1** (Models + Service Helper):
```bash
# Terminal 1: Implement priority field
- T001: Add priority field to dataclass
- T002: Update docstring
- T003: Update __str__() method

# Terminal 2: Implement validation
- T004: Add validate_priority() helper
```

**Sequential After Foundation**:
```bash
# Must complete T001-T004 before:
- T005-T009: Update service methods (depend on field + validation)
- T010-T014: Update CLI handlers (depend on service signatures)
- T015: Edge case testing (depends on all implementation)
```

---

## Testing Strategy

**Manual Console Testing** (no unit tests per spec NFR-019):

1. **Basic Priority Add**: Add task with each priority level (high/medium/low)
2. **Default Priority**: Add task with empty priority input → verify medium
3. **Priority Display**: List tasks → verify `[H]`, `[M]`, `[L]` indicators show correctly
4. **Priority Update**: Update task priority → verify change reflected in list
5. **Invalid Priority**: Enter invalid priority → verify error and re-prompt
6. **Case Insensitive**: Enter "HIGH", "MeDiUm", "low" → verify all normalize correctly
7. **Backward Compatibility**: Existing add/update operations work without priority
8. **Update Preservation**: Update title only → verify priority unchanged
9. **Empty List**: List with no tasks → verify "No tasks yet" message unchanged
10. **Long Task List**: Create 20+ tasks → verify priority column doesn't break formatting

---

## Code Quality Checklist

- [ ] All functions have type hints (including new priority parameters)
- [ ] All functions have Google-style docstrings
- [ ] PEP 8 compliant (run linter)
- [ ] No global variables
- [ ] Validation centralized (validate_priority function)
- [ ] Error messages are informative
- [ ] Default values maintain backward compatibility
- [ ] Priority field uses simple string type (no external dependencies)

---

## Constitutional Compliance Verification

| Principle | Status | Evidence |
|-----------|--------|----------|
| I. Spec-Driven Development | ✅ | research.md → plan.md → tasks.md → implementation |
| II. Test-First Development | ✅ | Acceptance criteria defined before tasks |
| III. Clean Code & Simplicity | ✅ | Type hints, docstrings, simple string field |
| IV. Modular Architecture | ✅ | Changes in models → service → main (layered) |
| V. In-Memory Storage Only | ✅ | Priority stored as string in Task dataclass |

**Feature Tier**: Intermediate (allowed per Constitution v1.1.0)

---

## File Modification Summary

| File | Lines Changed | Type | Description |
|------|---------------|------|-------------|
| src/models.py | ~8 | Modified | Add priority field, update display logic |
| src/todo_service.py | ~30 | Modified | Add validation, update add/update methods |
| src/main.py | ~25 | Modified | Update input handlers and list display |
| **Total** | **~63** | - | ~20% of existing codebase (~300 lines) |

---

## Success Criteria

✅ **Implementation Complete When**:
1. All 15 tasks checked off
2. All 5 independent test criteria pass
3. All 10 manual console tests pass
4. Code quality checklist complete
5. No constitutional violations

✅ **User Value Delivered**:
- Users can assign high/medium/low priority to tasks
- Priority visually indicated in task list
- Default priority reduces friction
- Input validation prevents errors
- Backward compatible with existing workflows

---

## Next Steps After Tasks Complete

1. **Manual Testing**: Execute all 10 console test scenarios
2. **Code Review**: Verify PEP 8, type hints, docstrings
3. **Git Commit**: Create commit with message referencing feature and constitution
4. **Documentation**: Update README.md with priority feature usage (optional)
5. **PHR**: Create prompt history record for implementation phase

---

**Generated**: 2025-12-29
**Ready for**: /sp.implement command
**Estimated Session**: Single session (15 atomic tasks, ~60 LOC, 3 files)
