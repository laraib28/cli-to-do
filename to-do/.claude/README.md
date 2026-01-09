# Claude Code Configuration Documentation

This directory contains agent and skill documentation for the Todo application's AI-powered features.

## Directory Structure

```
.claude/
├── README.md                      # This file - overview of agents and skills
├── agents/                        # Agent role definitions
│   └── ai-chat-agent.md          # Phase III AI Chat Agent documentation
├── skills/                        # Specialized skill documentation
│   ├── task-matching.md          # Fuzzy task search and matching
│   └── mcp-tool-usage.md         # MCP tool interaction patterns
└── commands/                      # Spec-Kit Plus commands (pre-existing)
    ├── sp.plan.md
    ├── sp.tasks.md
    └── ...
```

## Agents

### AI Chat Agent (`agents/ai-chat-agent.md`)

**Purpose**: Conversational interface for managing todo tasks via natural language

**Key Responsibilities**:
- Parse natural language requests into task operations
- Orchestrate MCP tool calls to execute operations
- Maintain conversation context across multiple turns
- Enforce user isolation and security

**Primary Tools**:
- 6 MCP tools (create, list, update, toggle, delete, get)
- Task matching skill for fuzzy search
- Context resolution for pronoun references

**Use Cases**:
- "Add buy milk with high priority" → Creates task
- "Show my incomplete tasks" → Lists filtered tasks
- "Change the grocery task to buy organic groceries" → Updates task
- "Mark it as done" → Completes task using context

## Skills

### Task Matching Skill (`skills/task-matching.md`)

**Purpose**: Intelligent task search with fuzzy matching and disambiguation

**Core Features**:
- Case-insensitive matching ("MILK" matches "buy milk")
- Partial/substring matching ("gym" matches "go to gym at 6pm")
- Single match → Direct action (no confirmation)
- Multiple matches → Disambiguation with IDs
- Zero matches → Clear "not found" message

**Critical Rules**:
- Always call `list_tasks` before claiming task doesn't exist
- Use exact search term when suggesting to create new task
- Never modify or rephrase user's search term

**Example Workflow**:
```
User: "Delete the grocery task"
1. Call list_tasks(title_query="grocery")
2. If 1 result → Delete directly
3. If 0 results → "I couldn't find a task named 'grocery'"
4. If 2+ results → "I found 3 tasks. Which one? (IDs: 5, 7, 12)"
```

### MCP Tool Usage Skill (`skills/mcp-tool-usage.md`)

**Purpose**: Standardized interaction with MCP tools for task operations

**Core Responsibilities**:
- Tool selection based on user intent
- Parameter validation and preparation
- User isolation enforcement (user_id on every call)
- Error handling and retry logic

**Available Tools**:
1. `create_task(title, description?, priority?)` - Create new task
2. `list_tasks(is_complete?, priority?, limit?, title_query?)` - List/search tasks
3. `update_task(task_id, title?, description?, priority?)` - Update existing task
4. `toggle_task_completion(task_id, is_complete)` - Mark complete/incomplete
5. `delete_task(task_id)` - Permanently delete task
6. `get_task(task_id)` - Get single task details

**Security Guarantees**:
- 100% user isolation (all queries filtered by user_id)
- Parameterized queries (SQL injection prevention)
- Input validation (type checking, length limits)

## Quick Reference

### When to Use Each Document

| Scenario | Document | Section |
|----------|----------|---------|
| Understanding AI chat agent behavior | `agents/ai-chat-agent.md` | RULES, WORKFLOW EXAMPLES |
| Implementing task search | `skills/task-matching.md` | WORKFLOW PATTERNS |
| Debugging "task not found" issues | `skills/task-matching.md` | CRITICAL RULES |
| Adding new MCP tool | `skills/mcp-tool-usage.md` | TOOLS |
| Handling tool errors | `skills/mcp-tool-usage.md` | ERROR HANDLING |
| Optimizing tool performance | `skills/mcp-tool-usage.md` | PERFORMANCE OPTIMIZATION |

### Common Workflows

#### Create Task
```
User → "Add buy milk with high priority"
  ↓
Agent → Extract: title="buy milk", priority="high"
  ↓
MCP Tool → create_task(title="buy milk", priority="high", user_id=42)
  ↓
Response → "✅ Task created: buy milk (ID: 7, Priority: high)"
```

#### Update Task by Name
```
User → "Change grocery to buy organic groceries"
  ↓
Agent → Extract: search="grocery", new_title="buy organic groceries"
  ↓
MCP Tool → list_tasks(title_query="grocery", user_id=42)
  ↓
Result → [{id: 5, title: "buy groceries", ...}] (1 match)
  ↓
MCP Tool → update_task(task_id=5, title="buy organic groceries", user_id=42)
  ↓
Response → "✅ Updated 'buy groceries' → 'buy organic groceries'"
```

#### List Filtered Tasks
```
User → "Show my high priority incomplete tasks"
  ↓
Agent → Extract: is_complete=false, priority="high"
  ↓
MCP Tool → list_tasks(is_complete=false, priority="high", user_id=42)
  ↓
Response → "You have 2 high-priority tasks:\n  - [3] Buy groceries\n  - [7] Finish project"
```

## Architecture Overview

```
┌─────────────────────────────────────────────┐
│           User (Web Chat Interface)         │
└────────────────┬────────────────────────────┘
                 │
                 │ Natural Language
                 │
┌────────────────▼────────────────────────────┐
│         AI Chat Agent (OpenAI GPT-4o)       │
│  - Intent classification                    │
│  - Parameter extraction                     │
│  - Task matching skill                      │
│  - Context management                       │
└────────────────┬────────────────────────────┘
                 │
                 │ MCP Tool Calls
                 │
┌────────────────▼────────────────────────────┐
│          MCP Server (FastAPI)               │
│  - User isolation enforcement               │
│  - Parameter validation                     │
│  - Database operations                      │
└────────────────┬────────────────────────────┘
                 │
                 │ SQL Queries
                 │
┌────────────────▼────────────────────────────┐
│      Neon PostgreSQL Database               │
│  - tasks table (user_id indexed)            │
│  - conversation_history table               │
└─────────────────────────────────────────────┘
```

## Development Guidelines

### For Agent Developers

1. **Always enforce user isolation**: Every operation must filter by user_id
2. **Use task matching skill**: Don't implement custom search logic
3. **Follow workflow patterns**: Refer to skill docs for multi-step operations
4. **Handle errors gracefully**: Never expose technical details to users
5. **Test security**: Verify no cross-user access is possible

### For Frontend Developers

1. **Send JWT token**: All `/api/chat` requests require authentication
2. **Handle loading states**: Show indicator while AI processes request
3. **Display errors clearly**: Present user-friendly error messages
4. **Implement retry**: Network failures should auto-retry with backoff

### For Backend Developers

1. **MCP tools only**: Never query database directly from agent code
2. **Validate all inputs**: Check types, lengths, and constraints
3. **Log tool calls**: Audit trail for debugging and security
4. **Monitor performance**: Track tool execution times (p95 < 100ms)

## Testing Strategy

### Unit Tests
- Agent intent classification (90%+ accuracy)
- Task matching (case-insensitive, partial matches)
- MCP tool parameter validation
- Error response formatting

### Integration Tests
- End-to-end workflows (create → list → update → delete)
- Multi-turn conversations with context
- Tool chaining (search → extract ID → update)

### Security Tests
- User isolation (User A cannot access User B's tasks)
- SQL injection prevention (malicious inputs)
- XSS prevention (script tags in task titles)

### Performance Tests
- Response time (p95 < 3 seconds)
- Concurrent users (100 simultaneous sessions)
- Large task lists (100+ tasks)

## Troubleshooting

### "Task not found" when task exists

**Problem**: Agent claims task doesn't exist, but it's in database

**Solution**: Check `skills/task-matching.md` → Verify agent calls `list_tasks` before claiming not found

**Debug Steps**:
1. Check agent logs for `list_tasks` call
2. Verify search term matches task title (case-insensitive, partial match)
3. Confirm user_id matches (cross-user access blocked)

### Multiple matches when user expects single result

**Problem**: Agent asks "Which task?" for seemingly unique task

**Solution**: User has multiple tasks with similar names (e.g., "buy milk" and "buy almond milk")

**Resolution**:
1. Agent correctly disambiguates (per `task-matching.md`)
2. User should select specific task by ID
3. Or user should provide more specific search term

### Tool execution timeout

**Problem**: MCP tool takes >5 seconds, request fails

**Solution**: Check database performance, indexes on `user_id` and `title`

**Debug Steps**:
1. Check database query time (should be <50ms)
2. Verify indexes exist: `tasks(user_id)`, `tasks(user_id, created_at)`
3. Check OpenAI API latency separately

## References

### Specifications
- Phase III Spec: `/specs/003-phase3-ai-chatbot/spec.md`
- MCP Tools Spec: `/specs/003-phase3-ai-chatbot/contracts/mcp-tools-spec.md`
- API Spec: `/specs/003-phase3-ai-chatbot/contracts/api-spec.md`

### Implementation
- Agent Code: `/backend/app/ai/agent.py`
- System Prompts: `/backend/app/ai/prompts.py`
- MCP Server: `/backend/app/mcp/server.py`
- MCP Tools: `/backend/app/mcp/tools.py`

### Frontend
- Chat Page: `/frontend/app/chat/page.tsx`
- API Client: `/frontend/lib/api.ts`

---

**Last Updated**: 2026-01-07
**Project**: Todo Application - Phase III (AI Chat)
**Status**: Active
