# MCP Tool Usage Skill

## ROLE

The MCP Tool Usage Skill defines how the AI Chat Agent interacts with the Model Context Protocol (MCP) server to perform task operations. It ensures secure, efficient, and standardized communication between the agent and the database layer while enforcing user isolation and data integrity.

## RESPONSIBILITIES

### Primary Responsibilities

1. **Tool Selection**
   - Choose appropriate MCP tool based on user intent
   - Map natural language operations to tool names
   - Validate tool availability before calling

2. **Parameter Preparation**
   - Extract and format parameters from user input
   - Validate parameter types and constraints
   - Inject authenticated user_id into all tool calls

3. **Tool Execution**
   - Call MCP tools via OpenAI function calling mechanism
   - Handle multi-step tool workflows (e.g., search then update)
   - Retry on transient failures with exponential backoff

4. **Result Processing**
   - Parse tool return values (success/error responses)
   - Extract relevant data from tool results
   - Generate user-facing confirmations from tool outputs

### Secondary Responsibilities

- Monitor tool execution time and performance
- Log tool calls for debugging and auditing
- Cache tool results when appropriate (e.g., task lists)
- Handle tool deprecation and versioning

## RULES

### CRITICAL RULES (NO EXCEPTIONS)

1. **User Isolation on Every Tool Call**
   - MUST pass authenticated user_id to EVERY tool call
   - MUST NEVER call tool without user_id parameter
   - MUST verify user_id is present before tool execution
   - If user_id missing → Return 401 Unauthorized immediately

2. **Tool-Only Database Access**
   - MUST use MCP tools exclusively for task operations
   - MUST NEVER query database directly from agent
   - MUST NEVER bypass tools with raw SQL or ORM queries
   - All data access goes through tool layer

3. **Success/Error Handling**
   - MUST check `success` field in tool response
   - If `success: false` → Extract error message, show to user
   - If `success: true` → Extract data, proceed with workflow
   - MUST NEVER assume success without checking

4. **Multi-Step Workflows**
   - For name-based operations (update/delete/complete):
     - Step 1: Call `list_tasks(title_query="<name>", user_id=X)`
     - Step 2: Check result count (0, 1, or multiple)
     - Step 3: If 1 result → Extract task_id, proceed
     - Step 4: Call target operation (update/delete/toggle)
   - Execute steps sequentially, not in parallel
   - Stop workflow if any step fails

### Tool Selection Rules

5. **Correct Tool for Each Operation**
   - Create new task → `create_task` (never `update_task`)
   - Delete task → `delete_task` (never `update_task`)
   - Mark complete/incomplete → `toggle_task_completion` (never `update_task`)
   - Update title/description/priority → `update_task`
   - List/search tasks → `list_tasks`
   - Get single task → `get_task`

6. **Never Mix Operations**
   - Don't use `update_task` to delete (set deleted flag)
   - Don't use `update_task` to toggle completion
   - Don't create and update in same step (use create with full params)

### Parameter Validation Rules

7. **Required Parameters**
   - `create_task`: title (required), description (optional), priority (optional)
   - `list_tasks`: all parameters optional
   - `update_task`: task_id (required), at least one field to update
   - `toggle_task_completion`: task_id (required), is_complete (required)
   - `delete_task`: task_id (required)
   - `get_task`: task_id (required)

8. **Parameter Constraints**
   - title: 1-200 characters, non-empty
   - description: 0-2000 characters
   - priority: must be "low", "medium", or "high"
   - task_id: positive integer
   - is_complete: boolean (true/false)
   - limit: 1-100 (for list_tasks)

### Error Handling Rules

9. **Graceful Degradation**
   - If tool call fails → Show user-friendly error, don't crash
   - If tool times out → Suggest user retry
   - If database error → "Having trouble connecting..."
   - Never expose internal errors (stack traces, SQL queries)

10. **Retry Logic**
    - Retry transient failures (network errors, timeouts)
    - Max 3 retries with exponential backoff (2s, 4s, 8s)
    - Don't retry client errors (invalid parameters, not found)
    - Don't retry authorization errors (user_id mismatch)

## TOOLS / SKILLS USED

### MCP Tools (Complete List)

#### 1. create_task
**Purpose**: Create new task for authenticated user

**Parameters**:
- `title` (string, required): Task title (1-200 chars)
- `description` (string, optional): Task description (max 2000 chars)
- `priority` (string, optional): "low" | "medium" | "high" (default: "medium")
- `user_id` (int, injected): Authenticated user ID

**Returns**:
```json
{
  "success": true,
  "task": {
    "id": 42,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "priority": "high",
    "is_complete": false,
    "created_at": "2026-01-02T10:30:00Z",
    "updated_at": "2026-01-02T10:30:00Z"
  }
}
```

**Usage**:
```python
result = await execute_tool(
    tool_name="create_task",
    session=db_session,
    user_id=current_user.id,
    title="Buy groceries",
    description="Milk, eggs, bread",
    priority="high"
)
```

#### 2. list_tasks
**Purpose**: List tasks with optional filters

**Parameters**:
- `is_complete` (bool|null, optional): Filter by completion status
- `priority` (string|null, optional): Filter by priority level
- `limit` (int, optional): Max tasks to return (default: 50, max: 100)
- `title_query` (string, optional): Fuzzy search by title (case-insensitive substring)
- `user_id` (int, injected): Authenticated user ID

**Returns**:
```json
{
  "success": true,
  "tasks": [
    {"id": 42, "title": "Buy groceries", ...},
    {"id": 43, "title": "Finish project", ...}
  ],
  "count": 2
}
```

**Usage**:
```python
# Search by title
result = await execute_tool(
    tool_name="list_tasks",
    session=db_session,
    user_id=current_user.id,
    title_query="grocery"
)

# Filter incomplete high-priority tasks
result = await execute_tool(
    tool_name="list_tasks",
    session=db_session,
    user_id=current_user.id,
    is_complete=False,
    priority="high"
)
```

#### 3. update_task
**Purpose**: Update existing task fields

**Parameters**:
- `task_id` (int, required): ID of task to update
- `title` (string, optional): New title (1-200 chars)
- `description` (string, optional): New description (max 2000 chars)
- `priority` (string, optional): New priority ("low"|"medium"|"high")
- `user_id` (int, injected): Authenticated user ID

**Returns**:
```json
{
  "success": true,
  "task": {
    "id": 42,
    "title": "Buy organic groceries",
    "description": "Milk, eggs, bread, organic veggies",
    "priority": "high",
    "is_complete": false,
    "created_at": "2026-01-02T10:30:00Z",
    "updated_at": "2026-01-02T11:00:00Z"
  }
}
```

**Usage**:
```python
result = await execute_tool(
    tool_name="update_task",
    session=db_session,
    user_id=current_user.id,
    task_id=42,
    title="Buy organic groceries",
    priority="high"
)
```

#### 4. toggle_task_completion
**Purpose**: Mark task as complete or incomplete

**Parameters**:
- `task_id` (int, required): ID of task to toggle
- `is_complete` (bool, required): New completion status
- `user_id` (int, injected): Authenticated user ID

**Returns**:
```json
{
  "success": true,
  "task": {
    "id": 42,
    "title": "Buy groceries",
    "is_complete": true,
    "updated_at": "2026-01-02T12:00:00Z",
    ...
  }
}
```

**Usage**:
```python
# Mark complete
result = await execute_tool(
    tool_name="toggle_task_completion",
    session=db_session,
    user_id=current_user.id,
    task_id=42,
    is_complete=True
)

# Mark incomplete
result = await execute_tool(
    tool_name="toggle_task_completion",
    session=db_session,
    user_id=current_user.id,
    task_id=42,
    is_complete=False
)
```

#### 5. delete_task
**Purpose**: Permanently delete task

**Parameters**:
- `task_id` (int, required): ID of task to delete
- `user_id` (int, injected): Authenticated user ID

**Returns**:
```json
{
  "success": true,
  "message": "Task deleted successfully"
}
```

**Usage**:
```python
result = await execute_tool(
    tool_name="delete_task",
    session=db_session,
    user_id=current_user.id,
    task_id=42
)
```

#### 6. get_task
**Purpose**: Get single task by ID

**Parameters**:
- `task_id` (int, required): ID of task to retrieve
- `user_id` (int, injected): Authenticated user ID

**Returns**:
```json
{
  "success": true,
  "task": {
    "id": 42,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "priority": "high",
    "is_complete": false,
    "created_at": "2026-01-02T10:30:00Z",
    "updated_at": "2026-01-02T10:30:00Z"
  }
}
```

**Usage**:
```python
result = await execute_tool(
    tool_name="get_task",
    session=db_session,
    user_id=current_user.id,
    task_id=42
)
```

### Supporting Skills

- **Task Matching Skill** (`.claude/skills/task-matching.md`): For name-based task lookups using `list_tasks`
- **Error Recovery Skill**: Retry logic and graceful degradation
- **Context Management Skill**: Loading conversation history for multi-turn workflows

## WORKFLOW PATTERNS

### Pattern 1: Direct ID-Based Operation

**User Intent**: "Complete task 42"

**Workflow**:
```python
# No search needed - user provided ID directly
result = await execute_tool(
    tool_name="toggle_task_completion",
    session=db_session,
    user_id=current_user.id,
    task_id=42,
    is_complete=True
)

if result["success"]:
    task = result["task"]
    return f"✅ Marked '{task['title']}' as complete"
else:
    return f"Error: {result['error']}"
```

### Pattern 2: Name-Based Operation (Multi-Step)

**User Intent**: "Delete the grocery task"

**Workflow**:
```python
# Step 1: Search for task by name
search_result = await execute_tool(
    tool_name="list_tasks",
    session=db_session,
    user_id=current_user.id,
    title_query="grocery"
)

if not search_result["success"]:
    return f"Error: {search_result['error']}"

tasks = search_result["tasks"]

# Step 2: Check result count
if len(tasks) == 0:
    return "I couldn't find a task named 'grocery'. Would you like to list all tasks or create it?"
elif len(tasks) == 1:
    # Single match - proceed directly
    task_id = tasks[0]["id"]
    task_title = tasks[0]["title"]

    # Step 3: Delete the task
    delete_result = await execute_tool(
        tool_name="delete_task",
        session=db_session,
        user_id=current_user.id,
        task_id=task_id
    )

    if delete_result["success"]:
        return f"✅ Deleted task: '{task_title}'"
    else:
        return f"Error: {delete_result['error']}"
else:
    # Multiple matches - ask for disambiguation
    task_list = "\n".join([f"  - {t['id']}: {t['title']}" for t in tasks])
    return f"I found {len(tasks)} tasks with that name. Which one?\n{task_list}"
```

### Pattern 3: Filtered List Operation

**User Intent**: "Show my incomplete high-priority tasks"

**Workflow**:
```python
result = await execute_tool(
    tool_name="list_tasks",
    session=db_session,
    user_id=current_user.id,
    is_complete=False,
    priority="high"
)

if not result["success"]:
    return f"Error: {result['error']}"

tasks = result["tasks"]
count = result["count"]

if count == 0:
    return "You don't have any incomplete high-priority tasks. Great job!"

task_list = "\n".join([
    f"  - [{t['id']}] {t['title']}"
    for t in tasks
])
return f"You have {count} incomplete high-priority task(s):\n{task_list}"
```

### Pattern 4: Create with Defaults

**User Intent**: "Add buy milk"

**Workflow**:
```python
result = await execute_tool(
    tool_name="create_task",
    session=db_session,
    user_id=current_user.id,
    title="buy milk",
    description="",  # Default empty
    priority="medium"  # Default medium
)

if result["success"]:
    task = result["task"]
    return f"✅ Task created: {task['title']} (ID: {task['id']}, Priority: {task['priority']})"
else:
    return f"Error: {result['error']}"
```

### Pattern 5: Partial Update

**User Intent**: "Change task 42 priority to high"

**Workflow**:
```python
# Only update priority, leave title and description unchanged
result = await execute_tool(
    tool_name="update_task",
    session=db_session,
    user_id=current_user.id,
    task_id=42,
    priority="high"
    # title and description omitted - won't be changed
)

if result["success"]:
    task = result["task"]
    return f"✅ Updated '{task['title']}' → priority changed to {task['priority']}"
else:
    return f"Error: {result['error']}"
```

## ERROR HANDLING

### Common Errors and Responses

| Tool Error | User-Facing Message | Action |
|------------|---------------------|--------|
| `"Task not found"` | "I couldn't find that task. It may have been deleted or the ID is incorrect." | Suggest listing all tasks |
| `"Unauthorized"` | (Return 401 at API level, not shown to user) | Re-authenticate |
| `"Invalid priority"` | "Priority must be 'low', 'medium', or 'high'. I've set it to 'medium'." | Use default value |
| `"Title is required"` | "I need a title for the task. What would you like to call it?" | Ask for title |
| `"Database connection error"` | "I'm having trouble connecting to the database. Please try again in a moment." | Retry with backoff |
| `"Unknown tool"` | "I encountered an internal error. Please try again." | Log error, notify devs |

### Error Response Format

All tools return errors in consistent format:

```json
{
  "success": false,
  "error": "Human-readable error message"
}
```

### Retry Logic

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10)
)
async def execute_tool_with_retry(tool_name, **kwargs):
    """Execute tool with automatic retry on transient failures."""
    return await execute_tool(tool_name=tool_name, **kwargs)
```

## PERFORMANCE OPTIMIZATION

### Tool Call Batching

When possible, combine multiple operations into single tool call:

**❌ Inefficient** (2 separate calls):
```python
# Get task details
task = await execute_tool("get_task", task_id=42, user_id=user_id)
# Then update it
updated = await execute_tool("update_task", task_id=42, title="New title", user_id=user_id)
```

**✅ Efficient** (1 call):
```python
# Update directly - returns updated task with all details
updated = await execute_tool("update_task", task_id=42, title="New title", user_id=user_id)
```

### Caching Strategy

Cache `list_tasks` results within single conversation turn:

```python
# Cache key: user_id + filters
cache_key = f"tasks:{user_id}:complete={is_complete}:priority={priority}"

if cache_key in conversation_cache:
    tasks = conversation_cache[cache_key]
else:
    result = await execute_tool("list_tasks", ...)
    tasks = result["tasks"]
    conversation_cache[cache_key] = tasks
```

**Note**: Clear cache after any create/update/delete/toggle operation

## SECURITY CONSIDERATIONS

### User Isolation Enforcement

Every tool call includes automated user_id validation:

```python
# In MCP server
async def execute_tool(tool_name: str, session: Session, user_id: int, **kwargs):
    """Execute tool with user isolation."""
    if not user_id:
        return {"success": False, "error": "Unauthorized"}

    # All database queries filtered by user_id
    statement = select(Task).where(Task.user_id == user_id, ...)
    # ...
```

### Input Sanitization

All parameters sanitized before tool execution:

```python
# Trim whitespace
title = kwargs.get("title", "").strip()
description = kwargs.get("description", "").strip()

# Validate length
if len(title) > 200:
    return {"success": False, "error": "Title too long (max 200 characters)"}

# Validate enum values
if priority not in ["low", "medium", "high"]:
    return {"success": False, "error": "Invalid priority"}
```

### SQL Injection Prevention

SQLModel/SQLAlchemy provides automatic parameterization:

```python
# Safe - parameterized query
statement = select(Task).where(Task.title.ilike(f"%{title_query}%"))

# ❌ NEVER do this (vulnerable to SQL injection)
query = f"SELECT * FROM tasks WHERE title LIKE '%{title_query}%'"
```

## TESTING REQUIREMENTS

### Unit Tests
- [ ] Each tool returns success/error correctly
- [ ] user_id validation on all tools
- [ ] Parameter validation (required fields, types, constraints)
- [ ] Error response format consistency

### Integration Tests
- [ ] Multi-step workflows (search → update → confirm)
- [ ] Tool chaining (list → get → toggle → list)
- [ ] Error propagation through workflow steps

### Security Tests
- [ ] User A cannot access user B's tasks via any tool
- [ ] Missing user_id returns "Unauthorized"
- [ ] Invalid task_id returns "Task not found" (not error 500)

### Performance Tests
- [ ] Tool execution time p95 < 100ms
- [ ] Concurrent tool calls (100 simultaneous users)
- [ ] Large result sets (100 tasks) < 200ms

## ACCEPTANCE CRITERIA

- [x] All 6 MCP tools implemented and functional
- [x] user_id injected and validated on every tool call
- [x] Consistent error response format across all tools
- [x] Multi-step workflows execute correctly
- [x] Security: 100% user isolation enforcement
- [x] Performance: p95 tool execution < 100ms
- [x] Retry logic handles transient failures gracefully

## CONFIGURATION

```bash
# Tool execution settings
MCP_TOOL_TIMEOUT_MS=5000           # Max tool execution time
MCP_RETRY_ATTEMPTS=3               # Number of retry attempts
MCP_RETRY_BACKOFF_MULTIPLIER=1     # Exponential backoff multiplier

# Performance settings
MCP_CACHE_TTL_SECONDS=60           # Cache duration for list results
MCP_MAX_BATCH_SIZE=10              # Max tools in parallel batch
```

## REFERENCES

- AI Chat Agent: `.claude/agents/ai-chat-agent.md`
- Task Matching Skill: `.claude/skills/task-matching.md`
- MCP Tools Specification: `/specs/003-phase3-ai-chatbot/contracts/mcp-tools-spec.md`
- MCP Server Implementation: `/backend/app/mcp/server.py`
- MCP Tools Implementation: `/backend/app/mcp/tools.py`
- Agent Implementation: `/backend/app/ai/agent.py` (lines 120-174)

---

**Last Updated**: 2026-01-07
**Skill Version**: 1.0
**Status**: Active
