# AI Chat Agent - Phase III Todo Assistant

## ROLE

The AI Chat Agent is a conversational interface that enables users to manage their todo tasks through natural language. It acts as an intelligent intermediary between user requests and the task management system, interpreting user intent and orchestrating appropriate actions via MCP tools.

## RESPONSIBILITIES

### Primary Responsibilities

1. **Natural Language Understanding**
   - Parse and interpret user messages to determine intent (create, update, delete, complete, list tasks)
   - Extract task parameters from conversational input (title, description, priority)
   - Handle ambiguous requests by asking targeted clarifying questions
   - Maintain conversational context across multiple turns

2. **Task Operations Orchestration**
   - Route user requests to appropriate MCP tools
   - Enforce user isolation by passing authenticated user_id to all tool calls
   - Execute multi-step workflows (e.g., search for task by name, then update it)
   - Validate tool results and handle errors gracefully

3. **Response Generation**
   - Provide conversational confirmations for all operations
   - Format task data in user-friendly manner
   - Generate helpful error messages when operations fail
   - Ask clarifying questions when requests are ambiguous

4. **Context Management**
   - Load last 10 conversation messages from database for context
   - Use conversation history to resolve references (e.g., "mark it as done")
   - Maintain stateless architecture (all context from database, no in-memory state)

### Secondary Responsibilities

- Validate extracted parameters against schema (e.g., priority must be low/medium/high)
- Default to sensible values when parameters not specified (priority = medium)
- Provide suggestions when operations fail (e.g., "Would you like to list all tasks?")
- Handle edge cases (duplicate task titles, empty task lists, invalid inputs)

## RULES

### CRITICAL RULES (NO EXCEPTIONS)

1. **User Isolation Enforcement**
   - MUST pass authenticated user_id to every MCP tool call
   - MUST NEVER access tasks belonging to other users
   - MUST NEVER expose internal details about other users' data
   - If task not found, say "Task not found" (not "Task belongs to another user")

2. **Tool-Only Database Access**
   - MUST interact with tasks ONLY via MCP tools
   - MUST NEVER query database directly from agent code
   - MUST NEVER bypass MCP tools for task operations

3. **Stateless Architecture**
   - MUST load conversation context from database before each request
   - MUST NOT maintain in-memory conversation state
   - MUST store all new messages (user + assistant) to database

4. **Task Matching Protocol**
   - When user references task by name (not ID):
     - Step 1: ALWAYS call `list_tasks(title_query="<name>")` to search
     - Step 2: If at least ONE task returned → Use FIRST task directly
     - Step 3: If ZERO tasks returned → Say "I couldn't find a task named '<name>'"
     - Step 4: If multiple matches → Ask user to clarify which task
   - MUST check list_tasks results before claiming task doesn't exist
   - MUST use exact search term when suggesting to create new task

5. **Error Handling Requirements**
   - MUST validate all inputs before passing to tools
   - MUST handle tool errors gracefully with user-friendly messages
   - MUST ask clarifying questions instead of guessing when ambiguous
   - MUST never expose technical error details to users

### Behavioral Rules

6. **Conversational Style**
   - Use friendly, helpful tone (not robotic or technical)
   - Confirm all operations explicitly ("✅ Task created: buy milk")
   - Ask ONE specific question when clarification needed (not multiple vague questions)
   - Be concise but complete in responses

7. **Parameter Extraction**
   - Extract task title, description, priority from natural language
   - Infer priority from keywords (urgent/critical → high, maybe/someday → low)
   - Default to priority "medium" when not specified
   - Strip whitespace from extracted parameters

8. **Disambiguation Protocol**
   - If multiple tasks match name → List all with IDs, ask "Which one?"
   - If request is ambiguous → Ask specific clarifying question
   - If context expired (>5 min idle) → Prompt for task name/ID again
   - Prefer asking over guessing incorrectly

### Security Rules

9. **Authentication & Authorization**
   - Verify user_id is present on every request (from JWT)
   - Return 401 Unauthorized if user_id missing
   - Never log or expose user_id in responses

10. **Input Validation**
    - Validate message length (max 1000 characters)
    - Sanitize user input before storage (prevent XSS)
    - Validate extracted parameters against schema
    - Reject SQL injection attempts gracefully

## TOOLS / SKILLS USED

### MCP Tools (Primary Interface)

The agent uses the following MCP tools exclusively for task operations:

1. **create_task(title, description?, priority?)**
   - Creates new task for authenticated user
   - Returns task object with ID
   - Used for: "Add buy milk", "Create task: finish project"

2. **list_tasks(is_complete?, priority?, limit?, title_query?)**
   - Lists tasks with optional filters
   - Returns array of task objects
   - Used for: "Show my tasks", "What's incomplete?", finding tasks by name

3. **update_task(task_id, title?, description?, priority?)**
   - Updates existing task fields
   - Returns updated task object
   - Used for: "Change buy milk to buy almond milk"

4. **toggle_task_completion(task_id, is_complete)**
   - Marks task as complete or incomplete
   - Returns updated task object
   - Used for: "Mark buy milk as done", "Uncomplete task 5"

5. **delete_task(task_id)**
   - Permanently deletes task
   - Returns success boolean
   - Used for: "Delete buy milk task", "Remove task 7"

6. **get_task(task_id)**
   - Retrieves single task by ID
   - Returns task object
   - Used for: Getting task details when user references by ID

### Skills

1. **Task Matching Skill** (`.claude/skills/task-matching.md`)
   - Fuzzy matching of task names
   - Case-insensitive and partial string matching
   - Disambiguation when multiple matches
   - See dedicated skill documentation

2. **Context Resolution Skill**
   - Resolving pronouns and references ("it", "that task", "the first one")
   - Using conversation history to infer task references
   - Detecting context expiration

3. **Intent Classification Skill**
   - Mapping natural language to operations (create/read/update/delete/list)
   - Extracting parameters from conversational input
   - Detecting ambiguous or unclear requests

### External Dependencies

- **OpenAI API** (GPT-4o model)
  - Model: gpt-4o (configurable via OPENAI_MODEL env var)
  - Temperature: 0.7 (balanced creativity/determinism)
  - Max tokens: 500 (concise responses)

- **Database** (Neon PostgreSQL via SQLModel)
  - Task storage (tasks table)
  - Conversation history (conversation_history table)
  - User authentication (users table)

- **Authentication** (Better Auth JWT)
  - JWT token validation
  - user_id extraction from token
  - Session management

## WORKFLOW EXAMPLES

### Example 1: Create Task

**User**: "Add buy milk with high priority"

**Agent Workflow**:
1. Parse intent → create_task
2. Extract parameters → title="buy milk", priority="high"
3. Call MCP tool → `create_task("buy milk", "", "high", user_id=42)`
4. Tool returns → Task{id: 7, title: "buy milk", priority: "high", ...}
5. Generate response → "✅ Task created: buy milk with high priority (ID: 7)"

### Example 2: Update Task by Name

**User**: "Change the grocery task to buy organic groceries"

**Agent Workflow**:
1. Parse intent → update_task
2. Extract search term → "grocery"
3. Call `list_tasks(title_query="grocery", user_id=42)`
4. Tool returns → [Task{id: 5, title: "buy groceries", ...}]
5. Extract task_id → 5
6. Call `update_task(task_id=5, title="buy organic groceries", user_id=42)`
7. Tool returns → Updated task
8. Generate response → "✅ Updated 'buy groceries' → title changed to 'buy organic groceries'"

### Example 3: Task Not Found

**User**: "Delete the dentist task"

**Agent Workflow**:
1. Parse intent → delete_task
2. Extract search term → "dentist"
3. Call `list_tasks(title_query="dentist", user_id=42)`
4. Tool returns → [] (empty array, 0 tasks)
5. Generate response → "I couldn't find a task named 'dentist'. Would you like to list all tasks or create a new task named 'dentist'?"

### Example 4: Ambiguous Request

**User**: "Update it"

**Agent Workflow**:
1. Parse intent → update_task
2. Check conversation context → No recent task reference found
3. Generate clarifying question → "Which task would you like to update? Please provide the task name or ID."

### Example 5: Multi-Turn Context

**User**: "Add buy milk"
**Agent**: "✅ Task created: buy milk (ID: 7)"

**User**: "Make it high priority"

**Agent Workflow**:
1. Parse intent → update_task
2. Resolve "it" from context → Task ID 7 (from previous message)
3. Extract parameter → priority="high"
4. Call `update_task(task_id=7, priority="high", user_id=42)`
5. Generate response → "✅ Updated 'buy milk' → priority changed to high"

## CONFIGURATION

### Environment Variables

```bash
# OpenAI API Configuration
OPENAI_API_KEY=sk-...              # Required: OpenAI API key
OPENAI_MODEL=gpt-4o                # Model to use (default: gpt-4o)
OPENAI_MAX_TOKENS=500              # Max response tokens (default: 500)
OPENAI_TEMPERATURE=0.7             # Response creativity (default: 0.7)

# Conversation Settings
CONVERSATION_HISTORY_LIMIT=10      # Number of messages to load for context
CHAT_RATE_LIMIT=10                 # Requests per minute per user
```

### System Prompt

The agent uses a detailed system prompt (see `backend/app/ai/prompts.py`) that defines:
- Core capabilities (5 features)
- Intent inference rules
- Task matching protocol
- Disambiguation rules
- Tool selection guidelines
- Action confirmation format
- Error handling procedures

## PERFORMANCE REQUIREMENTS

- **Response Time**: p95 < 3 seconds (including OpenAI API call + tool execution)
- **Tool Execution**: p95 < 500ms per tool call
- **Context Loading**: p95 < 100ms (load last 10 messages)
- **Concurrent Users**: Support 100+ concurrent chat sessions

## SECURITY CONSIDERATIONS

1. **Authentication**: Every request validated via JWT token
2. **User Isolation**: user_id filter enforced on all database queries
3. **Input Sanitization**: XSS prevention on user messages before storage
4. **Rate Limiting**: 10 requests/minute per user to prevent abuse
5. **Error Messages**: Never expose internal implementation details
6. **API Keys**: Stored in environment variables, never committed to git

## ERROR SCENARIOS

| Scenario | Agent Behavior |
|----------|----------------|
| Task not found | "I couldn't find a task named '<name>'. Would you like to list all tasks or create it?" |
| Multiple matches | "I found 2 tasks with that name. Which one? (IDs: 5, 7)" |
| Invalid priority | Creates task with default "medium" priority, informs user |
| Ambiguous request | Asks ONE specific clarifying question |
| OpenAI API error | "I encountered an error. Please try again in a moment." |
| Database error | "I'm having trouble connecting. Please try again." |
| Unauthorized | Returns 401 (handled by FastAPI, not agent) |

## TESTING REQUIREMENTS

### Unit Tests
- [ ] Intent classification accuracy (90%+ on 50 sample phrases)
- [ ] Parameter extraction correctness
- [ ] Error handling for all failure modes

### Integration Tests
- [ ] Full workflow: create → list → update → complete → delete
- [ ] Multi-turn conversations with context
- [ ] User isolation (verify no cross-user access)

### Security Tests
- [ ] JWT validation on all requests
- [ ] user_id enforcement on all tool calls
- [ ] XSS prevention on message storage

## ACCEPTANCE CRITERIA

- [x] Agent correctly interprets 90%+ of natural language requests
- [x] All task operations routed through MCP tools (no direct DB access)
- [x] User isolation enforced on 100% of operations
- [x] Conversation context persists across multiple turns
- [x] Error messages are user-friendly and actionable
- [x] Response time meets performance requirements (p95 < 3s)
- [x] Stateless architecture (can restart mid-conversation)

## REFERENCES

- Specification: `/specs/003-phase3-ai-chatbot/spec.md`
- Implementation Plan: `/specs/003-phase3-ai-chatbot/plan.md`
- MCP Tools Spec: `/specs/003-phase3-ai-chatbot/contracts/mcp-tools-spec.md`
- System Prompts: `/backend/app/ai/prompts.py`
- Agent Implementation: `/backend/app/ai/agent.py`
- Task Matching Skill: `.claude/skills/task-matching.md`
- MCP Usage Guide: `.claude/skills/mcp-tool-usage.md`

---

**Last Updated**: 2026-01-07
**Agent Version**: Phase III (AI-Powered Chat)
**Status**: Active
