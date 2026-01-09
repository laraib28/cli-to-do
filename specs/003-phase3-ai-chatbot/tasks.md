# Tasks: Phase III - AI-Powered Todo Chatbot

**Input**: Design documents from `/specs/003-phase3-ai-chatbot/`

**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/api-spec.md, contracts/mcp-tools-spec.md, quickstart.md

**Tests**: Manual testing only (no automated test tasks for MVP).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

---

## Checklist Format (REQUIRED)

Every task MUST strictly follow this format:

```text
- [ ] T### [P] [US#] Description with file path
```

- **[P]**: Can run in parallel (different files, no dependencies)
- **[US#]**: User story label for story phases only
- **File paths**: Must be included for tasks that touch code/config

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Dependency installation and environment/config setup.

- [X] T001 Verify backend dependencies for Phase III in backend/requirements.txt (OpenAI + MCP + retry + rate limiting)
- [X] T002 [P] Add OpenAI config vars to backend/.env.example (OPENAI_API_KEY, OPENAI_MODEL, OPENAI_MAX_TOKENS, OPENAI_TEMPERATURE)
- [X] T003 [P] Add conversation/rate-limit vars to backend/.env.example (CONVERSATION_HISTORY_LIMIT, CHAT_RATE_LIMIT_PER_MINUTE)
- [ ] T004 [P] Add frontend chat UI dependency to frontend/package.json (ChatKit package: @pusher/chatkit-client)
- [X] T005 [P] Confirm frontend env var includes NEXT_PUBLIC_API_URL in frontend/.env.example

**Acceptance checks**:
- [ ] backend/requirements.txt contains Phase III-required packages
- [ ] backend/.env.example documents Phase III env vars (no secrets)
- [ ] frontend/package.json updated with ChatKit dependency

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

### 2A) Database Schema (Conversation History)

- [X] T00- [ ] T006 Add ConversationHistory SQLModel to backend/app/models.py (id, user_id, role, content, created_at)
- [X] T00- [ ] T007 Update User SQLModel in backend/app/models.py to add conversation_history relationship
- [X] T00- [ ] T008 Create Alembic migration to add conversation_history table in backend/alembic/versions/ (per specs/003-phase3-ai-chatbot/data-model.md)
- [X] T00- [ ] T009 Add helper(s) for conversation-history queries in backend/app/database.py (reuse get_session pattern)

### 2B) API Schemas (Chat)

- [X] T0- [ ] T010 [P] Add ChatRequest schema to backend/app/schemas.py (message: 1..1000 chars, strip whitespace)
- [X] T0- [ ] T011 [P] Add ChatMetadata + ChatResponse schema to backend/app/schemas.py (align with contracts/api-spec.md)

### 2C) MCP Server & Tools (Task Operations)

- [X] T0- [ ] T012 Create MCP package structure in backend/app/mcp/ (__init__.py, server.py, tools.py)
- [X] T0- [ ] T013 Implement MCP server tool registry in backend/app/mcp/server.py (list_tools/get_tool_definitions + execute_tool)
- [X] T0- [ ] T014 [P] Implement create_task tool in backend/app/mcp/tools.py (enforce user_id scoping)
- [X] T0- [ ] T015 [P] Implement list_tasks tool in backend/app/mcp/tools.py (filters: is_complete?, priority?, limit)
- [X] T0- [ ] T016 [P] Implement update_task tool in backend/app/mcp/tools.py (ownership check, partial updates)
- [X] T0- [ ] T017 [P] Implement toggle_task_completion tool in backend/app/mcp/tools.py (ownership check)
- [X] T0- [ ] T018 [P] Implement delete_task tool in backend/app/mcp/tools.py (ownership check)
- [X] T0- [ ] T019 [P] Implement get_task tool in backend/app/mcp/tools.py (ownership check)

### 2D) AI Agent Setup (Tool-Orchestrated)

- [X] T0- [ ] T020 Create AI package structure in backend/app/ai/ (__init__.py, prompts.py, agent.py)
- [X] T0- [ ] T021 Define SYSTEM_PROMPT for todo assistant in backend/app/ai/prompts.py (must ask clarifying questions on ambiguity)
- [X] T0- [ ] T022 Implement TodoAgent orchestration in backend/app/ai/agent.py (call OpenAI + tool loop using backend/app/mcp/server.py)
- [X] T0- [ ] T023 Implement conversation history load/save in backend/app/ai/agent.py (use ConversationHistory table; limit = CONVERSATION_HISTORY_LIMIT)

**Acceptance checks**:
- [ ] Alembic migration exists and applies cleanly
- [ ] MCP tools return consistent shape: {"success": bool, ...}
- [ ] Agent can call at least one MCP tool in a controlled test run

---

## Phase 3: User Story 1 - Natural Language Task Creation (Priority: P1) 🎯 MVP

**Goal**: Logged-in user can create tasks via natural language.

**Independent Test**: Login, open chat, send “Add buy groceries with high priority”, verify task created in DB with correct attributes.

### Backend (US1)

- [X] T0- [ ] T024 [US1] Add chat router in backend/app/routers/chat.py with POST /chat (mounted under /api)
- [X] T0- [ ] T025 [US1] Secure chat endpoint with JWT auth dependency (derive user_id from JWT; do NOT accept user_id from request body) in backend/app/routers/chat.py
- [X] T0- [ ] T026 [US1] Implement chat request flow in backend/app/routers/chat.py (validate → load context → run agent → store messages → return ChatResponse)

### Frontend (US1)

- [X] T0- [ ] T027 [US1] Create /chat route page in frontend/app/chat/page.tsx using ChatKit UI
- [X] T0- [ ] T028 [US1] Add chat API client function in frontend/lib/api.ts (POST /api/chat with credentials; body {message})
- [X] T0- [ ] T029 [US1] Add Chat page link in frontend/components/Navbar.tsx (visible when authenticated)

### Manual validation (US1)

- [ ] T030 [US1] Manual test: create task via chat and confirm it appears in dashboard after refresh (frontend/app/dashboard/page.tsx)

---

## Phase 4: User Story 2 - Natural Language Task Updates (Priority: P1) 🎯 MVP

**Goal**: Logged-in user can update task fields via natural language.

**Independent Test**: Create task “buy milk”; send “Change buy milk to buy almond milk”; verify title updated.

- [X] T031 [US2] Extend SYSTEM_PROMPT in backend/app/ai/prompts.py with update examples (by ID and by title)
- [X] T032 [US2] Add task lookup strategy for “by title” updates (handle duplicates by asking follow-up) in backend/app/ai/prompts.py
- [ ] T033 [US2] Manual test: update by ID and by title; confirm DB changes via dashboard

---

## Phase 5: User Story 3 - Natural Language Task Completion Toggle (Priority: P1) 🎯 MVP

**Goal**: Logged-in user can mark tasks complete/incomplete via natural language.

**Independent Test**: Create incomplete task; send “Mark buy milk as done”; verify is_complete=true.

- [X] T034 [US3] Extend SYSTEM_PROMPT in backend/app/ai/prompts.py with completion-toggle examples (complete + reopen)
- [X] T035 [US3] Ensure toggle_task_completion tool supports setting completion state via agent reasoning (per contracts/mcp-tools-spec.md)
- [ ] T036 [US3] Manual test: toggle by ID and by title; handle ambiguous “mark it done” by asking clarification

---

## Phase 6: User Story 5 - Natural Language Task Listing & Search (Priority: P1) 🎯 MVP

**Goal**: Logged-in user can list/search tasks via natural language.

**Independent Test**: Create tasks with different priorities; ask “Show my high priority tasks”; verify filtered list.

- [X] T037 [US5] Extend SYSTEM_PROMPT in backend/app/ai/prompts.py with listing/search examples and expected formatting
- [X] T038 [US5] Ensure list_tasks tool supports filtering by completion + priority + limit in backend/app/mcp/tools.py
- [ ] T039 [US5] Manual test: list all, list incomplete, list high priority, search by keyword

---

## Phase 7: User Story 7 - Error Handling & Clarifications (Priority: P1) 🎯 MVP

**Goal**: AI handles errors gracefully and asks clarifying questions on ambiguity.

**Independent Test**: Send gibberish; verify helpful guidance.

- [X] T040 [US7] Add OpenAI error mapping in backend/app/routers/chat.py (429, 503, 500) aligned with contracts/api-spec.md
- [X] T041 [US7] Ensure MCP tools return “Task not found” for cross-user access attempts (no leakage) in backend/app/mcp/tools.py
- [X] T042 [US7] Add “capabilities” fallback response to SYSTEM_PROMPT (examples: add/update/complete/delete/show) in backend/app/ai/prompts.py
- [ ] T043 [US7] Manual test: ambiguous “update it”, “add it”, “mark it done” with insufficient context → clarifying question, no mutation

---

## Phase 8: User Story 8 - ChatKit Frontend Integration (Priority: P1) 🎯 MVP

**Goal**: Chat UI is accessible in-app and uses existing auth.

**Independent Test**: Login → /chat → send message → see response.

- [X] T044 [US8] Protect /chat route in frontend/middleware.ts (treat /chat as protected like /dashboard)
- [X] T045 [US8] Add loading/disabled-send UX to frontend/app/chat/page.tsx while awaiting /api/chat response
- [X] T046 [US8] Add basic error display on chat page for failed requests (429/503/500) in frontend/app/chat/page.tsx
- [ ] T047 [US8] Manual test: unauthenticated /chat redirects to /login; authenticated flow works

---

## Phase 9: User Story 4 - Natural Language Task Deletion (Priority: P2)

**Goal**: Logged-in user can delete tasks via natural language.

**Independent Test**: Create task; send “Delete <task>”; verify removed.

- [X] T048 [US4] Extend SYSTEM_PROMPT in backend/app/ai/prompts.py with deletion examples and confirmation rules
- [X] T049 [US4] Ensure delete_task tool exists and is user-scoped in backend/app/mcp/tools.py
- [ ] T050 [US4] Manual test: delete by ID and by title; verify cross-user deletion blocked

---

## Phase 10: User Story 6 - Conversational Context & Multi-Turn (Priority: P2)

**Goal**: Agent can use recent conversation context (DB-backed) for multi-turn follow-ups.

**Independent Test**: “Add buy milk” then “Make it high priority” → updates newly created task.

- [X] T051 [US6] Confirm conversation history is included in OpenAI messages in backend/app/ai/agent.py (limit=CONVERSATION_HISTORY_LIMIT)
- [X] T052 [US6] Add prompt guidance for pronoun resolution using recent messages in backend/app/ai/prompts.py
- [ ] T053 [US6] Manual test: “Complete the first one” after listing; confirm correct target

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: Non-story improvements across the feature.

- [ ] T054 Add chat rate limiting (10 req/min/user) in backend/app/routers/chat.py (slowapi)
- [ ] T055 [P] Add basic observability logs for tool calls in backend/app/mcp/tools.py
- [X] T056 [P] Ensure chat input validation caps to 1000 chars in backend/app/schemas.py and frontend/app/chat/page.tsx
- [ ] T057 [P] Update backend/README.md with Phase III setup notes (env vars + migration) in backend/README.md
- [ ] T058 [P] Update frontend/README.md with Phase III chat usage notes in frontend/README.md
- [ ] T059 [P] Update root README.md with Phase III overview and link to specs/003-phase3-ai-chatbot/quickstart.md
- [ ] T060 Validate quickstart.md end-to-end and correct inconsistencies if found (specs/003-phase3-ai-chatbot/quickstart.md)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)** → blocks nothing, but required before Phase 2
- **Phase 2 (Foundational)** → BLOCKS all user stories
- **Phases 3–8 (P1 stories)** → MVP scope
- **Phases 9–10 (P2 stories)** → post-MVP
- **Phase 11 (Polish)** → after MVP or as-needed

### User Story Dependency Graph

- Setup → Foundational → {US1, US2, US3, US5, US7, US8} → {US4, US6} → Polish

---

## Parallel Opportunities

- Phase 1: T002–T005 can run in parallel.
- Phase 2: Schema work (T006–T009) can proceed while API schemas (T010–T011) are added.
- Phase 2: MCP tools (T014–T019) are parallelizable after T012–T013 skeleton exists.

---

## Parallel Example: User Story 1

Once Phase 2 completes:

```text
Run in parallel:
- T027 [US1] Create frontend/app/chat/page.tsx using ChatKit UI
- T028 [US1] Add chat API client function in frontend/lib/api.ts

Then:
- T029 [US1] Update frontend/components/Navbar.tsx to link /chat
```

---

## Implementation Strategy

### Suggested MVP Scope

- **MVP**: Phase 1 + Phase 2 + US1 + US8 (chat UI + auth-protected route + create-task happy path)
- **Then**: US5 (listing), US3 (completion), US2 (updates), US7 (robust clarification/error handling)

---

## Format Validation

- [ ] Every task line begins with `- [ ] T###`
- [ ] Every story task includes `[US#]`
- [ ] Every code/config task includes an exact file path
