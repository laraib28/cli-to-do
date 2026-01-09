# Documentation Index - .claude Directory

Complete index of agent and skill documentation for the Todo Application AI features.

## 📋 Quick Navigation

| Category | File | Purpose |
|----------|------|---------|
| **Overview** | [README.md](.claude/README.md) | Architecture, workflows, and quick reference |
| **Agent** | [ai-chat-agent.md](.claude/agents/ai-chat-agent.md) | Phase III AI Chat Agent role and responsibilities |
| **Skill** | [task-matching.md](.claude/skills/task-matching.md) | Fuzzy task search and disambiguation logic |
| **Skill** | [mcp-tool-usage.md](.claude/skills/mcp-tool-usage.md) | MCP tool interaction patterns and security |

## 📁 Directory Structure

```
.claude/
├── README.md                      # Architecture overview and quick reference
├── INDEX.md                       # This file - complete documentation index
│
├── agents/                        # Agent role definitions
│   └── ai-chat-agent.md          # ⭐ Phase III AI Chat Agent
│
├── skills/                        # Specialized skill documentation
│   ├── task-matching.md          # ⭐ Fuzzy task search and matching
│   └── mcp-tool-usage.md         # ⭐ MCP tool usage patterns
│
└── commands/                      # Spec-Kit Plus commands (pre-existing)
    ├── sp.plan.md
    ├── sp.tasks.md
    ├── sp.implement.md
    └── ...
```

## 📖 Documentation Details

### Agents

#### AI Chat Agent (`agents/ai-chat-agent.md`)
**Lines**: ~500+ lines
**Purpose**: Complete specification of the conversational AI agent for task management

**Sections**:
- **ROLE**: Agent's primary function and scope
- **RESPONSIBILITIES**: Primary and secondary duties
- **RULES**: Critical rules (NO EXCEPTIONS), behavioral rules, security rules
- **TOOLS / SKILLS USED**: MCP tools, skills, external dependencies
- **WORKFLOW EXAMPLES**: 5 detailed workflow examples with step-by-step execution
- **CONFIGURATION**: Environment variables and system prompts
- **PERFORMANCE REQUIREMENTS**: Response times and scalability
- **SECURITY CONSIDERATIONS**: Authentication, isolation, sanitization
- **ERROR SCENARIOS**: Common errors and agent behavior
- **TESTING REQUIREMENTS**: Unit, integration, and security tests
- **ACCEPTANCE CRITERIA**: Quality gates and success metrics

**Key Features**:
- User isolation enforcement (100% secure, no cross-user access)
- Stateless architecture (conversation context from database)
- Multi-turn conversation support (last 10 messages)
- Natural language understanding (intent classification, parameter extraction)
- Error handling and graceful degradation

**Use Cases**:
1. Create task: "Add buy milk with high priority"
2. Update task: "Change grocery to buy organic groceries"
3. Complete task: "Mark it as done" (context-aware)
4. List tasks: "Show my high priority incomplete tasks"
5. Delete task: "Delete the dentist task"

---

### Skills

#### Task Matching Skill (`skills/task-matching.md`)
**Lines**: ~400+ lines
**Purpose**: Intelligent task search with fuzzy matching and disambiguation

**Sections**:
- **ROLE**: Skill's purpose in task identification
- **RESPONSIBILITIES**: Search, disambiguation, not-found handling
- **RULES**: Critical matching protocol, anti-patterns
- **TOOLS / SKILLS USED**: list_tasks tool, supporting operations
- **WORKFLOW PATTERNS**: Single match, no match, multiple matches, partial match
- **MATCHING ALGORITHM**: Step-by-step matching logic with SQL examples
- **ERROR SCENARIOS**: All edge cases and behaviors
- **ANTI-PATTERNS**: What NOT to do (with examples)
- **TESTING REQUIREMENTS**: Unit tests for each scenario
- **PERFORMANCE REQUIREMENTS**: Query time targets

**Critical Rules**:
1. ✅ **Always search before "not found"**: Call `list_tasks` first, ALWAYS
2. ✅ **Single match = direct action**: Use first result, no confirmation
3. ✅ **Zero matches = exact term**: Suggest create with EXACT search term
4. ✅ **Multiple matches = disambiguate**: List all, ask user to select

**Workflow Examples**:
- Single match: "Delete grocery" → 1 result → Delete directly
- No match: "Complete dentist" → 0 results → "I couldn't find 'dentist'"
- Multiple: "Mark milk done" → 2 results → "Which one? (IDs: 3, 7)"

**Bug Fixes Implemented**:
- Never suggest different task name when not found
- Never skip list_tasks call before claiming not found
- Always use first result when exactly one match exists

---

#### MCP Tool Usage Skill (`skills/mcp-tool-usage.md`)
**Lines**: ~600+ lines
**Purpose**: Standardized MCP tool interaction with security and performance

**Sections**:
- **ROLE**: MCP layer communication protocol
- **RESPONSIBILITIES**: Tool selection, parameter prep, execution, result processing
- **RULES**: User isolation, tool-only access, success/error handling
- **TOOLS / SKILLS USED**: Complete reference for all 6 MCP tools
- **WORKFLOW PATTERNS**: 5 common patterns (ID-based, name-based, filtered, create, update)
- **ERROR HANDLING**: Error types, responses, retry logic
- **PERFORMANCE OPTIMIZATION**: Batching, caching strategies
- **SECURITY CONSIDERATIONS**: User isolation, input sanitization, SQL injection prevention
- **TESTING REQUIREMENTS**: Unit, integration, security, performance tests

**Available Tools**:
1. **create_task**(title, description?, priority?) → Task
2. **list_tasks**(is_complete?, priority?, limit?, title_query?) → Task[]
3. **update_task**(task_id, title?, description?, priority?) → Task
4. **toggle_task_completion**(task_id, is_complete) → Task
5. **delete_task**(task_id) → bool
6. **get_task**(task_id) → Task

**Security Features**:
- user_id injected on every tool call (from JWT)
- Row-level security (WHERE user_id = X on all queries)
- Parameterized queries (SQL injection prevention)
- Input validation (types, lengths, enums)

**Performance Targets**:
- Tool execution: p95 < 100ms
- Database query: p95 < 50ms
- Concurrent requests: 100 simultaneous users

**Error Handling**:
- Consistent error format: `{success: false, error: "message"}`
- Retry with exponential backoff (max 3 attempts)
- User-friendly error messages (no technical jargon)

---

## 🎯 Quick Lookups

### By Use Case

| What You Need | Where to Look |
|---------------|---------------|
| Understand AI chat behavior | `agents/ai-chat-agent.md` → RULES |
| Implement task search | `skills/task-matching.md` → WORKFLOW PATTERNS |
| Debug "not found" error | `skills/task-matching.md` → CRITICAL RULES |
| Add new MCP tool | `skills/mcp-tool-usage.md` → TOOLS |
| Handle tool errors | `skills/mcp-tool-usage.md` → ERROR HANDLING |
| Optimize performance | `skills/mcp-tool-usage.md` → PERFORMANCE OPTIMIZATION |
| Security best practices | `skills/mcp-tool-usage.md` → SECURITY CONSIDERATIONS |
| Test agent behavior | `agents/ai-chat-agent.md` → TESTING REQUIREMENTS |

### By Role

| Role | Primary Documents |
|------|-------------------|
| **AI/ML Engineer** | `agents/ai-chat-agent.md`, `skills/task-matching.md` |
| **Backend Developer** | `skills/mcp-tool-usage.md`, `agents/ai-chat-agent.md` |
| **Frontend Developer** | `README.md` → Architecture, API patterns |
| **QA Engineer** | All docs → TESTING REQUIREMENTS sections |
| **Security Engineer** | All docs → SECURITY CONSIDERATIONS sections |
| **Product Manager** | `agents/ai-chat-agent.md` → WORKFLOW EXAMPLES |

### By Phase

| Phase | Documents |
|-------|-----------|
| **Phase I (CLI)** | Not covered (separate implementation) |
| **Phase II (Web)** | Not covered (separate implementation) |
| **Phase III (AI Chat)** | ⭐ All `.claude/` documentation |

## 🔧 Implementation Checklist

Use this checklist when implementing or debugging AI chat features:

### Agent Implementation
- [ ] Read `agents/ai-chat-agent.md` → ROLE, RESPONSIBILITIES, RULES
- [ ] Implement intent classification (create, update, delete, complete, list)
- [ ] Implement parameter extraction (title, description, priority)
- [ ] Add conversation context loading (last 10 messages from DB)
- [ ] Verify user_id injection on all tool calls
- [ ] Test error handling for all scenarios
- [ ] Validate against ACCEPTANCE CRITERIA

### Task Matching Implementation
- [ ] Read `skills/task-matching.md` → CRITICAL RULES
- [ ] Always call `list_tasks` before "not found"
- [ ] Use first result directly when exactly 1 match
- [ ] Suggest exact search term when 0 matches
- [ ] Disambiguate when 2+ matches
- [ ] Test all 4 workflow patterns
- [ ] Verify case-insensitive and partial matching works

### MCP Tool Integration
- [ ] Read `skills/mcp-tool-usage.md` → TOOLS, RULES
- [ ] Implement all 6 MCP tools with user_id validation
- [ ] Add error handling with consistent format
- [ ] Implement retry logic (3 attempts, exponential backoff)
- [ ] Add input validation (types, lengths, constraints)
- [ ] Test security (user isolation, SQL injection prevention)
- [ ] Measure performance (p95 < 100ms)

### Security Verification
- [ ] User isolation enforced on all tool calls
- [ ] JWT validation on all `/api/chat` requests
- [ ] Input sanitization (XSS prevention)
- [ ] SQL injection prevention (parameterized queries)
- [ ] No cross-user data access (test with 2 users)
- [ ] Rate limiting (10 requests/min per user)

### Testing
- [ ] Unit tests: Intent classification (90%+ accuracy)
- [ ] Unit tests: Task matching (all 4 patterns)
- [ ] Unit tests: MCP tool validation
- [ ] Integration tests: Full workflows (create → update → delete)
- [ ] Security tests: User isolation, injection prevention
- [ ] Performance tests: p95 response time < 3s

## 📚 Related Documentation

### Project Specifications
- Phase III Spec: `/specs/003-phase3-ai-chatbot/spec.md`
- Implementation Plan: `/specs/003-phase3-ai-chatbot/plan.md`
- Tasks Breakdown: `/specs/003-phase3-ai-chatbot/tasks.md`
- MCP Tools Spec: `/specs/003-phase3-ai-chatbot/contracts/mcp-tools-spec.md`
- API Spec: `/specs/003-phase3-ai-chatbot/contracts/api-spec.md`
- Data Model: `/specs/003-phase3-ai-chatbot/data-model.md`

### Implementation Files
- Agent Code: `/backend/app/ai/agent.py`
- System Prompts: `/backend/app/ai/prompts.py`
- MCP Server: `/backend/app/mcp/server.py`
- MCP Tools: `/backend/app/mcp/tools.py`
- Chat Router: `/backend/app/routers/chat.py`
- Chat Frontend: `/frontend/app/chat/page.tsx`

## 🔄 Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-01-07 | Initial documentation creation |
|     |            | - AI Chat Agent specification |
|     |            | - Task Matching Skill with bug fixes |
|     |            | - MCP Tool Usage patterns |
|     |            | - README and INDEX |

## 📧 Support

For questions or issues:
1. Check relevant documentation section
2. Review WORKFLOW EXAMPLES for your use case
3. Consult TROUBLESHOOTING in README.md
4. Refer to project specifications in `/specs/`

---

**Last Updated**: 2026-01-07
**Documentation Version**: 1.0
**Project**: Todo Application - Phase III (AI-Powered Chat)
**Status**: Active
