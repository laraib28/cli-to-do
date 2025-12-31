# Research: Priority Support for CLI Todo Application

**Feature**: Task Priority Support (high/medium/low)
**Date**: 2025-12-29
**Status**: Design Research Complete
**Constitutional Compliance**: Intermediate-level feature (allowed per Constitution v1.1.0)

## Overview

This document captures the research and design decisions for adding priority support to the existing CLI todo application. Priority support is classified as an **intermediate-level feature** per the amended constitution (v1.1.0), meaning it must maintain all core principles while enhancing usability.

## Design Decisions

### Decision 1: Priority Representation

**Decision**: Use string literal type with three values: "high", "medium", "low"

**Rationale**:
- Simple to implement and validate (no external enum dependency)
- Readable in code and user-facing prompts
- Aligns with Python 3.8+ typing.Literal for type safety
- No need for integer mapping or complex data structures
- Maintains "Clean Code & Simplicity" principle

**Alternatives Considered**:
1. **Integer enum (1=low, 2=medium, 3=high)**: Rejected - less readable, requires mental mapping
2. **Custom Priority class**: Rejected - violates YAGNI, adds unnecessary complexity
3. **Single character (H/M/L)**: Rejected - less clear in display and user prompts

**Constitutional Alignment**: ✅ Clean Code & Simplicity, Zero Dependencies

---

### Decision 2: Default Priority Value

**Decision**: Default to "medium" priority when not explicitly specified

**Rationale**:
- Most tasks are medium priority in practice
- Reduces user friction for quick task entry
- Backward compatible with existing add_task() calls
- Follows principle of least surprise
- Constitution specifies: "Default priority: medium"

**Alternatives Considered**:
1. **No default (required field)**: Rejected - adds friction to basic task addition
2. **Default to "low"**: Rejected - doesn't match typical user mental model

**Constitutional Alignment**: ✅ Usability enhancement, Backward compatible

---

### Decision 3: Priority Field Storage

**Decision**: Add `priority: str = "medium"` field to Task dataclass

**Rationale**:
- Dataclass automatically handles default values
- Maintains in-memory storage (no persistence)
- Minimal change to existing Task model (single field addition)
- Type hint ensures validation at development time
- No migration needed (in-memory only)

**Alternatives Considered**:
1. **Separate PriorityTask subclass**: Rejected - unnecessary inheritance complexity
2. **Dictionary metadata field**: Rejected - less type-safe, harder to validate

**Constitutional Alignment**: ✅ In-Memory Storage Only, Modular Architecture, Clean Code

---

### Decision 4: Priority Display Format

**Decision**: Use visual indicators in task list display:
- `[H]` for high priority (uppercase, brackets)
- `[M]` for medium priority
- `[L]` for low priority

**Rationale**:
- Compact representation (3 chars total)
- Visually distinct from completion status `[ ]` or `[x]`
- No external dependencies (no colored terminal libraries)
- Maintains table alignment
- Easy to scan visually

**Alternatives Considered**:
1. **Full word display ("HIGH", "MEDIUM", "LOW")**: Rejected - takes too much space, breaks table formatting
2. **Colored text (red/yellow/green)**: Rejected - requires external library or ANSI codes complexity
3. **Emoji indicators**: Rejected - encoding issues, not professional
4. **No indicator (text-only "high"/"medium"/"low" column)**: Considered viable but less visually scannable

**Constitutional Alignment**: ✅ Zero Dependencies, Clean Code, Usability

---

### Decision 5: Priority Input and Validation

**Decision**: Prompt user with "Priority (high/medium/low, default: medium):" and validate against allowed values

**Rationale**:
- Clear user guidance with inline examples
- Validates input against ["high", "medium", "low"]
- Case-insensitive input (convert to lowercase before validation)
- Empty input → defaults to "medium"
- Invalid input → re-prompt with error message
- Consistent with existing input validation patterns (title validation)

**Alternatives Considered**:
1. **Numbered menu (1=high, 2=medium, 3=low)**: Rejected - adds extra navigation step
2. **Single letter input (h/m/l)**: Rejected - less explicit, prone to typos
3. **No validation (accept any string)**: Rejected - violates input validation requirements

**Constitutional Alignment**: ✅ Input Validation, Error Handling, Usability

---

### Decision 6: Update Operation Priority Modification

**Decision**: Allow priority update in existing `handle_update()` with optional prompt: "New priority (high/medium/low, press Enter to keep current):"

**Rationale**:
- Consistent with existing update pattern (optional title/description)
- Single operation to update all task attributes
- No new menu option needed
- Follows existing UX pattern

**Alternatives Considered**:
1. **Separate "Change Priority" menu option**: Rejected - menu bloat, inconsistent with update pattern
2. **Priority-only update command**: Rejected - violates DRY, duplicates update logic

**Constitutional Alignment**: ✅ Consistency, YAGNI, Modular Architecture

---

### Decision 7: Task List Display Layout

**Decision**: Update table header and Task.__str__() to include priority column:

```
ID   Priority Status   Title                  Description
──────────────────────────────────────────────────────────────────
1    [H]      [x]      Buy milk               Whole milk, 2 liters
2    [M]      [ ]      Call dentist           Annual checkup
```

**Rationale**:
- Priority displayed between ID and Status for logical grouping
- Maintains existing column widths for title/description
- Single-line format (no multi-line tasks)
- Aligns with existing display logic

**Alternatives Considered**:
1. **Priority at end of row**: Rejected - less prominent, harder to scan
2. **Priority replaces status**: Rejected - both are needed
3. **Separate priority-sorted list command**: Deferred - sorting is future intermediate feature

**Constitutional Alignment**: ✅ Usability, Clean Code, Simplicity

---

### Decision 8: API Signature Changes

**Decision**: Update TodoService.add_task() signature to:
```python
def add_task(self, title: str, description: str = "", priority: str = "medium") -> Task
```

And TodoService.update_task() to:
```python
def update_task(self, task_id: int, title: Optional[str] = None,
                description: Optional[str] = None, priority: Optional[str] = None) -> bool
```

**Rationale**:
- Backward compatible (priority defaults to "medium")
- Optional parameter follows existing pattern
- Type hints maintain code quality
- Validation performed inside method (centralized)

**Alternatives Considered**:
1. **Separate add_task_with_priority() method**: Rejected - violates DRY
2. **Pass priority in kwargs dict**: Rejected - less type-safe

**Constitutional Alignment**: ✅ Clean Code (type hints), Backward Compatibility

---

### Decision 9: Validation Strategy

**Decision**: Implement validation helper function:
```python
def validate_priority(priority: str) -> str:
    """Validate and normalize priority value.

    Args:
        priority: Priority string (case-insensitive).

    Returns:
        Normalized priority ("high", "medium", or "low").

    Raises:
        ValueError: If priority is not valid.
    """
    normalized = priority.strip().lower()
    if normalized not in ["high", "medium", "low"]:
        raise ValueError(f"Invalid priority '{priority}'. Must be high, medium, or low.")
    return normalized
```

**Rationale**:
- Centralized validation logic (DRY)
- Reusable in add and update operations
- Clear error messages
- Case-insensitive (user-friendly)
- Raises ValueError consistent with existing error handling

**Alternatives Considered**:
1. **Inline validation in each function**: Rejected - violates DRY
2. **Silent fallback to default**: Rejected - hides user errors
3. **Regex validation**: Rejected - overkill for simple string matching

**Constitutional Alignment**: ✅ DRY, Error Handling, Clean Code

---

## Implementation Impact Analysis

### Files to Modify

1. **src/models.py** (Task dataclass):
   - Add `priority: str = "medium"` field
   - Update `__str__()` to include priority display `[H]`/`[M]`/`[L]`
   - Update docstring to document priority attribute
   - **Risk**: Low - single field addition, backward compatible

2. **src/todo_service.py** (TodoService class):
   - Add `validate_priority()` helper function
   - Update `add_task()` signature with `priority: str = "medium"` parameter
   - Add priority validation in `add_task()`
   - Update `update_task()` signature with `priority: Optional[str] = None` parameter
   - Add priority validation and update logic in `update_task()`
   - Update docstrings
   - **Risk**: Low - backward compatible signatures, validation centralized

3. **src/main.py** (CLI interface):
   - Update `handle_add()` to prompt for priority with default
   - Add priority input validation loop
   - Update `handle_update()` to prompt for new priority (optional)
   - Add priority validation in update handler
   - Update `handle_list()` table header to include "Priority" column
   - Update docstrings
   - **Risk**: Low - follows existing input patterns

### Files to Create

1. **specs/001-cli-todo-app/priority-enhancement-spec.md** (optional):
   - Supplementary spec documenting priority feature requirements
   - User stories for priority support
   - Acceptance criteria
   - **Decision**: Defer - can extend existing spec.md instead

### Constitutional Compliance Verification

| Principle | Compliance | Evidence |
|-----------|-----------|----------|
| **I. Spec-Driven Development** | ✅ PASS | This research.md is Phase 0; plan.md/tasks.md will follow |
| **II. Test-First Development** | ✅ PASS | Acceptance scenarios will be defined before implementation |
| **III. Clean Code & Simplicity** | ✅ PASS | Type hints, docstrings, simple string field, minimal complexity |
| **IV. Modular Architecture** | ✅ PASS | Changes localized to models, service, main layers |
| **V. In-Memory Storage Only** | ✅ PASS | Priority stored as string field in Task dataclass (in-memory) |

**Feature Tier**: Intermediate (allowed per Constitution v1.1.0 Section "Intermediate-Level Features")

---

## Non-Functional Requirements

### Performance
- **NFR-P1**: Priority field adds negligible memory overhead (3-6 bytes per task)
- **NFR-P2**: Priority validation adds < 1ms per operation (simple string comparison)
- **NFR-P3**: Display rendering unchanged (< 100ms for 1000 tasks)

### Usability
- **NFR-U1**: Priority prompt uses clear language with examples
- **NFR-U2**: Default value minimizes friction for quick task entry
- **NFR-U3**: Validation errors provide actionable guidance
- **NFR-U4**: Visual priority indicators are scannable at a glance

### Maintainability
- **NFR-M1**: Validation logic centralized (single function)
- **NFR-M2**: Type hints ensure compile-time checking (Python 3.8+ typing)
- **NFR-M3**: Changes are backward compatible with existing code

### Constraints
- **NFR-C1**: Zero external dependencies (no enum, no colored terminal libs)
- **NFR-C2**: Python 3.8+ compatible (typing.Literal available)
- **NFR-C3**: Platform-agnostic (no OS-specific features)
- **NFR-C4**: No persistence (priority resets on app restart per in-memory-only principle)

---

## Edge Cases and Error Handling

1. **Invalid priority input during add**:
   - Input: "urgent", "1", "HIGH!"
   - Behavior: Display error "Invalid priority 'urgent'. Must be high, medium, or low." and re-prompt

2. **Empty priority input during add**:
   - Input: "" (empty string)
   - Behavior: Default to "medium" silently

3. **Case variations**:
   - Input: "HIGH", "High", "HiGh"
   - Behavior: Normalize to "high" (case-insensitive)

4. **Priority input during update (keep current)**:
   - Input: "" (press Enter)
   - Behavior: Preserve existing priority value (no change)

5. **Whitespace in priority input**:
   - Input: "  high  ", "\tmedium\n"
   - Behavior: Strip whitespace, normalize to "high"/"medium"

6. **Long task lists with priority**:
   - Scenario: 100+ tasks with mixed priorities
   - Behavior: Display renders correctly, no truncation of priority column

7. **Backward compatibility**:
   - Scenario: Existing code calls `add_task(title, description)` without priority
   - Behavior: Defaults to "medium" priority (no error)

---

## Testing Strategy

### Unit Test Scenarios (structure for later implementation)

1. **Task model**:
   - Task with default priority is "medium"
   - Task with explicit "high" priority stores correctly
   - Task.__str__() displays "[H]", "[M]", "[L]" correctly

2. **TodoService validation**:
   - validate_priority("high") returns "high"
   - validate_priority("HIGH") returns "high" (case-insensitive)
   - validate_priority("urgent") raises ValueError
   - validate_priority("  medium  ") returns "medium" (whitespace stripped)

3. **TodoService add_task**:
   - add_task(title) defaults to "medium"
   - add_task(title, description, "high") creates high-priority task
   - add_task(title, description, "invalid") raises ValueError

4. **TodoService update_task**:
   - update_task(id, priority="low") changes priority to "low"
   - update_task(id, priority="invalid") raises ValueError
   - update_task(id) without priority parameter preserves existing priority

### Manual Console Test Scenarios

1. **Happy path - add with priority**:
   - Add task "Buy milk" with priority "high"
   - Verify list shows `[H]` indicator

2. **Happy path - add with default**:
   - Add task "Call dentist" with no priority (press Enter)
   - Verify list shows `[M]` indicator

3. **Happy path - update priority**:
   - Update task 1 priority from "high" to "low"
   - Verify list shows `[L]` indicator

4. **Error - invalid priority during add**:
   - Attempt to add task with priority "urgent"
   - Verify error message and re-prompt

5. **Error - invalid priority during update**:
   - Attempt to update task priority to "critical"
   - Verify error message and task unchanged

---

## Risks and Mitigation

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| Breaking existing add_task() calls | Low | Medium | Use default parameter value for backward compatibility |
| User confusion about priority values | Low | Low | Clear inline examples in prompts, validation errors |
| Display formatting breaks with priority column | Low | Medium | Test with long titles/descriptions, adjust column widths if needed |
| Type hint compatibility with Python 3.8 | Low | Low | Verify typing.Literal availability, fallback to str type if needed |

---

## Dependencies and Prerequisites

**Internal Dependencies** (existing code):
- Task dataclass (src/models.py) - will be extended
- TodoService class (src/todo_service.py) - will be extended
- CLI handlers (src/main.py) - will be extended

**External Dependencies**: None (zero external packages)

**Python Version**: 3.8+ (for typing.Literal support)

**Constitutional Prerequisites**:
- ✅ Constitution v1.1.0 amendment allowing intermediate features (COMPLETE)
- ⏳ Specification for priority support (NEXT: create spec or extend existing spec.md)
- ⏳ Implementation plan (NEXT: create plan.md)
- ⏳ Task breakdown (NEXT: create tasks.md)

---

## Best Practices Applied

1. **Type Safety**: Use type hints (str, Optional[str]) for all priority parameters
2. **Input Validation**: Centralized validate_priority() function with clear error messages
3. **Backward Compatibility**: Default parameter values ensure existing code works unchanged
4. **DRY Principle**: Single validation function reused in add and update operations
5. **User-Centered Design**: Clear prompts, inline examples, case-insensitive input
6. **Error Handling**: Raise ValueError with actionable messages (consistent with existing code)
7. **Documentation**: Update all docstrings to reflect priority parameter
8. **Visual Design**: Compact priority indicators that don't disrupt table formatting

---

## Next Steps

1. ✅ **Phase 0 Complete**: Research and design decisions documented
2. **Phase 1 - Design & Contracts** (NEXT):
   - Create or update `data-model.md` with priority field specification
   - Create or update `contracts/cli-interface.md` with priority prompts
   - Update `quickstart.md` with priority usage examples
3. **Phase 2 - Planning**:
   - Update `plan.md` with priority implementation approach
   - Document architectural changes and file modifications
4. **Phase 3 - Task Breakdown**:
   - Create `tasks.md` with atomic tasks for priority implementation
   - Define task dependencies and ordering
5. **Phase 4 - Implementation**:
   - Execute tasks following TDD approach
   - Update PHR records

---

## References

- **Constitution**: `.specify/memory/constitution.md` (v1.1.0)
- **Existing Spec**: `specs/001-cli-todo-app/spec.md`
- **Existing Plan**: `specs/001-cli-todo-app/plan.md`
- **Existing Tasks**: `specs/001-cli-todo-app/tasks.md`
- **Current Implementation**: `src/models.py`, `src/todo_service.py`, `src/main.py`

---

**Research Status**: ✅ COMPLETE - All design decisions resolved, no NEEDS CLARIFICATION remaining
