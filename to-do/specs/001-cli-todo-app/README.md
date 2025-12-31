# Command-Line Todo Application

A simple, interactive command-line todo application built with Python using the Spec-Driven Development (SDD) methodology. This project demonstrates the complete Agentic Dev Stack workflow from constitution to implementation.

## Features

✅ **Add Tasks** - Create tasks with title and optional description
✅ **View Tasks** - Display all tasks in formatted table
✅ **Toggle Completion** - Mark tasks as complete or incomplete
✅ **Update Tasks** - Modify task title and/or description
✅ **Delete Tasks** - Remove tasks from the list

## Quick Start

### Prerequisites

- Python 3.8 or higher
- No external dependencies (uses Python standard library only)

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd to-do

# No installation required - zero dependencies!
```

### Running the Application

```bash
python src/main.py
```

## Usage

The application presents an interactive menu:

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

### Example Session

```bash
# Add a task
Enter choice: 1
Title: Buy milk
Description (optional): Whole milk, 2 liters
✓ Task 1 added successfully!

# List tasks
Enter choice: 2
ID   Status   Title                  Description
──────────────────────────────────────────────────────────────────
1    [ ]      Buy milk               Whole milk, 2 liters

# Toggle completion
Enter choice: 5
Task ID: 1
✓ Task 1 marked as COMPLETE.

# View updated list
Enter choice: 2
ID   Status   Title                  Description
──────────────────────────────────────────────────────────────────
1    [x]      Buy milk               Whole milk, 2 liters

# Exit
Enter choice: 0
Goodbye!
```

## Project Structure

```
to-do/
├── .gitignore                  # Git ignore patterns
├── README.md                   # This file
├── CLAUDE.md                   # AI agent guidance
├── constitution.md             # Project governance (symlink)
├── .specify/
│   ├── memory/
│   │   └── constitution.md     # Project constitution
│   └── templates/              # Spec-Kit Plus templates
├── history/
│   └── prompts/                # Prompt History Records (PHRs)
│       ├── constitution/
│       └── cli-todo-app/
├── specs/
│   └── 001-cli-todo-app/
│       ├── spec.md             # Feature specification
│       ├── plan.md             # Implementation plan
│       ├── tasks.md            # Task breakdown
│       ├── data-model.md       # Data model design
│       ├── quickstart.md       # User guide
│       └── contracts/          # Interface contracts
├── specs_history/              # Versioned artifacts
│   ├── spec_v1.md
│   ├── plan_v1.md
│   └── tasks_v1.md
└── src/                        # Application source code
    ├── __init__.py
    ├── models.py               # Task dataclass
    ├── todo_service.py         # Business logic
    └── main.py                 # CLI interface
```

## Architecture

The application follows a clean, modular architecture with strict separation of concerns:

- **Data Model** (`models.py`): Task dataclass with toggle and display methods
- **Business Logic** (`todo_service.py`): TodoService class managing CRUD operations
- **CLI Interface** (`main.py`): User interaction and menu system

### Design Principles

- ✅ **In-Memory Storage**: Tasks stored in memory only (no persistence)
- ✅ **Zero Dependencies**: Python 3.8+ standard library only
- ✅ **Clean Code**: PEP 8 compliant, type hints, docstrings
- ✅ **Modular**: Clear separation of data, logic, and UI layers
- ✅ **YAGNI**: Only required features, no speculation

## Development Workflow

This project was built following the **Spec-Driven Development (SDD)** methodology using the Agentic Dev Stack:

1. **Constitution** → Define project principles and requirements
2. **Specification** → Document user stories and acceptance criteria
3. **Planning** → Design architecture and technical approach
4. **Tasks** → Break down into atomic, implementable units
5. **Implementation** → AI-generated code with full traceability

All workflow artifacts are preserved in `specs/` and `specs_history/` for complete audit trail.

## Testing

Manual console testing per specification. All 5 core features verified:

- ✅ Add task with validation (empty title handling)
- ✅ View tasks (empty list, formatted display, truncation)
- ✅ Toggle completion (status tracking, error handling)
- ✅ Update task (title/description modification, validation)
- ✅ Delete task (ID-based removal, error handling)

Edge cases tested:
- Empty title validation
- Non-integer ID inputs
- Invalid menu choices
- Empty task list operations
- Long text truncation
- ID gaps after deletion

## Technical Specifications

- **Language**: Python 3.8+
- **Dependencies**: Standard library only (dataclasses, typing, sys)
- **Storage**: In-memory (list of Task objects)
- **Platform**: Cross-platform (Linux, macOS, Windows)
- **Performance**: < 100ms per operation, < 50MB memory

## Constitution Compliance

This project strictly adheres to the project constitution:

- ✅ **Spec-Driven Development**: Complete workflow documentation
- ✅ **Test-First Development**: Acceptance scenarios before implementation
- ✅ **Clean Code & Simplicity**: PEP 8, type hints, docstrings, YAGNI
- ✅ **Modular Architecture**: Clear separation of concerns
- ✅ **In-Memory Storage Only**: No persistence mechanisms

## Contributing

This project follows strict spec-driven development. To contribute:

1. Review `constitution.md` for project principles
2. Follow the Agentic Dev Stack workflow (Constitution → Spec → Plan → Tasks → Implementation)
3. Ensure all changes are traceable to specifications
4. Maintain clean code standards (PEP 8, type hints, docstrings)

## License

This is a demonstration project for the Spec-Kit Plus hackathon.

## Documentation

For detailed information, see:

- **Specification**: `specs/001-cli-todo-app/spec.md`
- **Implementation Plan**: `specs/001-cli-todo-app/plan.md`
- **Task Breakdown**: `specs/001-cli-todo-app/tasks.md`
- **Quick Start Guide**: `specs/001-cli-todo-app/quickstart.md`
- **Data Model**: `specs/001-cli-todo-app/data-model.md`
- **CLI Contracts**: `specs/001-cli-todo-app/contracts/cli-interface.md`

## Contact

For questions about the Agentic Dev Stack workflow or Spec-Kit Plus:
- Review `CLAUDE.md` for AI agent guidance
- Check `history/prompts/` for prompt history records
- See `.specify/` for templates and scripts

---

**Built with**: Claude Code + Spec-Kit Plus
**Development Paradigm**: Spec-Driven Development (SDD)
**AI-Generated**: 100% (zero manual coding)
**Traceability**: Complete audit trail in `specs_history/`
