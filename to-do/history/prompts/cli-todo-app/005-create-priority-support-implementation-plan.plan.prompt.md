---
id: 005
title: Create priority support implementation plan
stage: plan
date: 2025-12-29
surface: agent
model: claude-sonnet-4.5
feature: cli-todo-app
branch: 001-cli-todo-app
user: unknown
command: sp.plan
labels: ["plan", "priority-support", "intermediate-feature", "enhancement"]
links:
  spec: specs/001-cli-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-cli-todo-app/research.md
  - specs/001-cli-todo-app/data-model.md
  - specs/001-cli-todo-app/contracts/cli-interface.md
  - specs/001-cli-todo-app/plan.md
tests:
  - Manual console testing scenarios defined in research.md
---

## Prompt

Add priority support (high/medium/low) to the existing CLI todo app, including input, validation, storage, and displaying priority in the task list.

## Response snapshot

Successfully completed Phase 0 (Research) and Phase 1 (Design & Contracts) for priority support implementation planning.

**Phase 0: Research (COMPLETE)**

Created comprehensive `research.md` documenting 9 critical design decisions:

1. **Priority Representation**: String literal "high"/"medium"/"low" (simple, readable, no dependencies)
2. **Default Value**: "medium" (reduces friction, backward compatible)
3. **Storage**: Add `priority: str = "medium"` field to Task dataclass
4. **Display Format**: Visual indicators `[H]`, `[M]`, `[L]` (compact, no external libs)
5. **Input Validation**: Prompt with inline examples, case-insensitive validation
6. **Update Operation**: Optional priority modification in existing update handler
7. **Display Layout**: Priority column between ID and Status
8. **API Signatures**: Backward-compatible default parameters in add_task()/update_task()
9. **Validation Strategy**: Centralized validate_priority() helper function (DRY)

**Phase 1: Design & Contracts (COMPLETE)**

1. **data-model.md Updated**:
   - Added `priority: str = "medium"` field to Task dataclass
   - Updated `__str__()` method to display priority indicators
   - Added priority field details (validation, normalization, display)
   - Updated usage examples with priority parameter
   - Added amendment history section

2. **contracts/cli-interface.md Updated**:
   - Updated "Add New Task" flow with priority prompt
   - Added priority input validation contract
   - Updated "List All Tasks" display format with Priority column
   - Updated "Update Task" flow with priority modification
   - Added comprehensive examples (success cases, error cases)

3. **plan.md Updated**:
   - Added "Priority Support Enhancement" section at top
   - Documented files to modify and rationale
   - Verified constitutional compliance for priority feature
   - Listed design artifacts created

**Files Modified**: 4 files (research.md created, data-model.md updated, contracts/cli-interface.md updated, plan.md updated)

**Constitutional Compliance**: ALL CHECKS PASSED ✅
- Spec-Driven Development: research → design → plan → tasks workflow
- Test-First Development: Acceptance scenarios defined in research.md
- Clean Code & Simplicity: Type hints, simple string field, minimal complexity
- Modular Architecture: Changes localized to models, service, main layers
- In-Memory Storage Only: Priority stored as string in dataclass (no persistence)

**Feature Tier**: Intermediate (explicitly allowed per Constitution v1.1.0)

**Implementation Impact**:
- src/models.py: Add priority field, update __str__() (~5 lines changed)
- src/todo_service.py: Add validate_priority(), update add_task()/update_task() (~25 lines changed)
- src/main.py: Update handle_add()/handle_update()/handle_list() (~30 lines changed)

Total estimated LOC change: ~60 lines (20% of codebase)

**Next Step**: Create tasks.md with atomic tasks for priority implementation

## Outcome

- ✅ Impact: Complete implementation plan created for priority support feature; Phase 0 research resolves all design questions; Phase 1 design artifacts updated with priority specifications; all constitutional gates passed
- 🧪 Tests: Manual console test scenarios defined (add with priority, update priority, invalid priority input, case-insensitive validation, default priority)
- 📁 Files: 4 files created/modified (research.md, data-model.md, contracts/cli-interface.md, plan.md)
- 🔁 Next prompts: Run /sp.tasks to generate task breakdown for priority implementation; then /sp.implement to execute tasks
- 🧠 Reflection: Planning workflow successfully demonstrates spec-driven approach for intermediate feature enhancement. Design decisions are well-documented with clear rationale, alternatives considered, and constitutional compliance verified. Backward compatibility maintained through default parameter values. All changes are minimal and focused (YAGNI principle).

## Evaluation notes (flywheel)

- Failure modes observed: None - all planning phases completed successfully
- Graders run and results (PASS/FAIL): PASS - constitutional compliance verified, design artifacts complete, implementation approach clear
- Prompt variant (if applicable): Priority support planning (intermediate feature enhancement)
- Next experiment (smallest change to try): Generate task breakdown, validate task granularity and dependencies, ensure tasks are atomic and implementable
