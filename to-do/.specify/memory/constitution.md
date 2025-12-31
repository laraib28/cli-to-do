# Command-Line Todo Application Constitution

<!--
Sync Impact Report:
- Version: 1.0.0 → 1.1.0
- Type: MINOR version bump (materially expanded guidance)
- Modified principles: None (principles unchanged)
- Modified sections:
  - Technical Constraints: Updated "No Advanced Features" → "Feature Tiers"
  - Functional Requirements: Added Intermediate-level features section
- Added sections:
  - Feature Progression Strategy (under Technical Constraints)
- Removed sections: None
- Rationale: Progression beyond basic MVP to allow intermediate features (priorities) while maintaining architectural simplicity
- Templates requiring updates:
  ✅ .specify/templates/plan-template.md (validated - no changes needed)
  ✅ .specify/templates/spec-template.md (validated - no changes needed)
  ✅ .specify/templates/tasks-template.md (validated - no changes needed)
- Follow-up TODOs: None
-->

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)

All development MUST follow the Agentic Dev Stack Workflow:
1. **Write Spec**: Generate detailed specification document including user stories, functional requirements, edge cases, input/output examples, and non-functional requirements
2. **Generate Plan**: Create high-level implementation plan outlining architecture, modules, dependencies, and risks
3. **Break into Tasks**: Decompose plan into small, atomic tasks implementable in one code generation step
4. **Implement via Claude Code**: Generate Python code snippets or full files, validate against specs
5. **Review and Iterate**: Self-review for alignment with clean code principles; generate updated specs/plans if gaps found

**Rationale**: Spec-driven development ensures complete traceability, reproducibility, and alignment with requirements. All iterations MUST be documented in `specs_history/` folder for audit trail.

### II. Test-First Development (NON-NEGOTIABLE)

TDD is mandatory for all functionality:
- Tests MUST be written before implementation
- Tests MUST be user-approved before implementation begins
- Red-Green-Refactor cycle strictly enforced
- Include in-code assertions or basic test functions
- Simulate user interactions in specifications

**Rationale**: Test-first approach prevents bugs, ensures requirements are met, and provides executable documentation of expected behavior.

### III. Clean Code & Simplicity

Code MUST adhere to these non-negotiable standards:
- Follow PEP 8 styling guidelines
- Use meaningful variable and function names
- Include docstrings for all classes and functions
- Apply type hints (e.g., `def add_task(title: str, description: str = "", priority: str = "medium") -> Task`)
- No global variables; use classes for state management
- YAGNI principle: implement only required features, no speculation
- Readability over cleverness

**Rationale**: Clean code reduces cognitive load, facilitates maintenance, and ensures the codebase remains accessible to reviewers and future developers.

### IV. Modular Architecture

Project structure MUST maintain clear separation of concerns:
- `/src` contains all source code with proper module organization
- Separate data models (e.g., `task.py`) from business logic (e.g., `todo_manager.py`) from UI (e.g., `main.py`)
- Entry point: `python src/main.py`
- Include `__init__.py` for proper package structure
- No external dependencies beyond Python standard library

**Rationale**: Modular design enables independent testing, easier debugging, and scalable architecture for future enhancements.

### V. In-Memory Storage Only

All data MUST be stored in memory using Python data structures:
- Use lists, dictionaries, or custom objects (e.g., Task class)
- NO persistent storage: no files, databases, or external systems
- Tasks reset on application restart
- State managed through class instances

**Rationale**: Simplifies implementation, removes I/O complexity, and focuses development on core CLI functionality and clean architecture.

## Functional Requirements

### Basic-Level Features (REQUIRED - MVP Complete ✅)

The application MUST implement all 5 basic-level features:

1. **Add Task**: Accept required title (string) and optional description (string); assign unique auto-incrementing ID; default status incomplete
2. **Delete Task**: Remove task by ID with graceful error handling for invalid IDs
3. **Update Task**: Modify task title or description by ID; prompt for new values; handle invalid IDs
4. **View Tasks**: List all tasks showing ID, title, description, and status (`[ ]` incomplete or `[x]` complete); show message if empty
5. **Mark Complete/Incomplete**: Toggle task completion status by ID; handle invalid IDs

### Intermediate-Level Features (ALLOWED)

The application MAY implement intermediate-level features that enhance usability without violating core principles:

1. **Task Priorities**: Assign priority levels (high/medium/low) to tasks
   - Default priority: medium
   - Display priority in task list with visual indicators
   - Allow priority modification during add and update operations
   - Maintain in-memory storage (no persistence requirement)
   - Rationale: Adds organizational value while maintaining architectural simplicity

2. **Task Filtering** (future consideration): Filter view by status or priority
   - Rationale: Enhances usability without adding persistence complexity

3. **Task Sorting** (future consideration): Sort tasks by ID, priority, or completion status
   - Rationale: Improves user experience while maintaining in-memory simplicity

### Advanced Features (EXPLICITLY FORBIDDEN)

The following features remain prohibited as they violate core principles:

- ❌ **Persistent Storage**: Files, databases, JSON, pickle, or any form of data persistence
- ❌ **Due Dates**: Temporal tracking requiring datetime management and persistence
- ❌ **Recurring Tasks**: Complex scheduling logic requiring persistence
- ❌ **Categories/Tags**: Complex taxonomy requiring advanced data structures
- ❌ **Search**: Full-text search requiring indexing complexity
- ❌ **Multi-user Support**: Authentication, authorization, concurrency control
- ❌ **Sync/Cloud**: Network I/O, external service dependencies
- ❌ **Attachments**: File handling, MIME types, storage management
- ❌ **Notifications**: External process coordination, scheduling
- ❌ **External Dependencies**: Third-party packages beyond Python stdlib

**Rationale**: These features introduce complexity that conflicts with the simplicity, in-memory storage, and zero-dependency principles.

## Feature Progression Strategy

### Tier Classification

**Basic (MVP)**: Core CRUD operations - foundational functionality
- Status: ✅ COMPLETE (all 5 features implemented)

**Intermediate**: Usability enhancements within constitutional bounds
- Examples: Priorities, filtering, sorting
- Criteria: Must maintain in-memory storage, zero external dependencies, architectural simplicity
- Status: 🟡 ALLOWED (requires spec → plan → tasks → implementation workflow)

**Advanced**: Features requiring principle violations
- Examples: Persistence, due dates, recurring tasks, external dependencies
- Status: ❌ PROHIBITED without constitutional amendment to MAJOR version

### Progression Rationale

The application has successfully completed the basic MVP tier. Intermediate features like task priorities represent a natural evolution that:

1. **Maintains Core Principles**: No violation of in-memory storage, clean code, modular architecture, or zero-dependency requirements
2. **Enhances User Value**: Provides organizational capabilities that improve real-world utility
3. **Preserves Simplicity**: Adds minimal complexity (single enum/string field) without architectural changes
4. **Demonstrates Maturity**: Shows capability to evolve beyond MVP while respecting constitutional boundaries

This tiered approach allows controlled growth while preventing feature creep that would compromise the project's foundational principles.

## User Interface & Error Handling

### CLI Design
- Interactive menu loop with numbered options (e.g., "1: Add, 2: View, 3: Update, 4: Delete, 5: Mark, 0: Exit")
- Use `input()` for commands with clear prompts and feedback
- Graceful exit handling
- Menu options may expand for intermediate features (e.g., "6: Filter by priority")

### Input Validation
- Validate non-empty titles
- Validate integer IDs
- Validate priority values (high/medium/low) for intermediate features
- Provide informative error messages
- Never crash on invalid input

**Rationale**: Robust error handling creates professional user experience and prevents data corruption or application crashes.

## Development Workflow

### Automated Code Generation
- All implementation MUST be generated by AI agent (Claude Code)
- No manual coding permitted
- Each phase guided by prompts documented in `CLAUDE.md`
- Track all inputs/outputs for full traceability

### Version Control & History
- Save each spec version as `specs_history/spec_vN.md`
- Save each plan version as `specs_history/plan_vN.md`
- Save task breakdowns as `specs_history/tasks_vN.md`
- Document all iterations showing improvements

### Quality Gates
- Code MUST pass linting via Spec-Kit Plus
- Self-review after each phase for alignment with principles
- Validate against spec before marking task complete

## Deliverables

The project repository MUST contain:

1. **constitution.md**: This governance document
2. **specs_history/**: All spec, plan, and task files from iterations
3. **src/**: Python source code files organized modularly
4. **README.md**: Setup instructions, running guide, demo commands, screenshots/GIFs
5. **CLAUDE.md**: All prompts used for code generation with inputs/outputs

## Success Criteria

Project is complete when:
- Application runs without errors and demonstrates all required features in console
- Code is clean, readable, and passes linting
- Full traceability: specs_history shows complete Agentic workflow
- Iterations demonstrate improvement (e.g., bug fixes from self-reviews)
- README provides clear instructions for judges to run and evaluate
- Intermediate features (if implemented) maintain constitutional compliance

## Technical Constraints

- **Python Version**: 3.8+ compatible
- **Dependencies**: Standard library only (e.g., `sys` for exits)
- **Platform**: Cross-platform (Linux, macOS, Windows)
- **Feature Tiers**:
  - ✅ Basic features: REQUIRED (complete)
  - 🟡 Intermediate features: ALLOWED (priorities, filtering, sorting)
  - ❌ Advanced features: PROHIBITED (persistence, due dates, recurring, external deps)

## Governance

### Constitution Authority
This constitution supersedes all other practices and documents. In case of conflict, this document prevails.

### Amendment Process
1. Amendments require explicit documentation of rationale
2. Version MUST be incremented according to semantic versioning:
   - MAJOR: Backward-incompatible principle removals or redefinitions
   - MINOR: New principles added or materially expanded guidance
   - PATCH: Clarifications, wording, typo fixes
3. Migration plan required for breaking changes
4. All amendments documented in Sync Impact Report

### Compliance
- All PRs and reviews MUST verify alignment with these principles
- Complexity MUST be justified against simplicity principle
- Deviations require explicit approval and documentation
- Use `CLAUDE.md` for runtime development guidance

### Conflict Resolution
If conflicts arise during development, prioritize in this order:
1. Core Principles (Section I-V)
2. Functional Requirements (Basic > Intermediate > Advanced prohibition)
3. Development Workflow
4. Technical Constraints

### Amendment History

**v1.0.0 → v1.1.0** (2025-12-29):
- **Type**: MINOR (materially expanded guidance)
- **Changes**:
  - Introduced three-tier feature classification (Basic/Intermediate/Advanced)
  - Allowed intermediate features (priorities, filtering, sorting) while maintaining core principles
  - Clarified prohibited advanced features with explicit rationale
  - Added Feature Progression Strategy section
- **Rationale**: Natural evolution beyond MVP to enhance user value while preserving constitutional integrity
- **Impact**: Enables priority support implementation without violating in-memory storage, clean code, modular architecture, or zero-dependency requirements

**Version**: 1.1.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-29
