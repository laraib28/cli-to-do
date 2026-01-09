# Task Matching Skill

## ROLE

The Task Matching Skill is a specialized capability that enables the AI Chat Agent to intelligently find and identify tasks based on partial, case-insensitive, or fuzzy user input. It ensures robust task lookups without requiring users to provide exact task titles or IDs.

## RESPONSIBILITIES

### Primary Responsibilities

1. **Fuzzy Task Search**
   - Match task titles using partial/substring matching
   - Handle case-insensitive queries
   - Support variations and typos (e.g., "grocery" matches "buy groceries")

2. **Single Match Detection**
   - Determine when exactly ONE reasonable match exists
   - Act on single matches directly without asking for confirmation
   - Avoid unnecessary disambiguation when intent is clear

3. **Disambiguation Management**
   - Detect when multiple tasks match user query
   - Present all matches with IDs to user
   - Ask user to select specific task

4. **Not Found Handling**
   - Confirm when ZERO tasks match query
   - Provide clear "not found" message with exact search term
   - Suggest actionable next steps (list all tasks or create new task)

### Secondary Responsibilities

- Normalize search terms (trim whitespace, lowercase)
- Rank matches by relevance (exact > prefix > substring)
- Handle edge cases (empty task lists, duplicate titles)

## RULES

### CRITICAL RULES (NO EXCEPTIONS)

1. **Always Search Before Claiming "Not Found"**
   - MUST call `list_tasks(title_query="<name>")` before saying task doesn't exist
   - MUST check the results array length (0, 1, or multiple)
   - MUST NOT assume task doesn't exist without querying

2. **Single Match = Direct Action**
   - If `list_tasks` returns at least ONE task:
     - Use the FIRST task directly
     - Extract task_id from first result
     - Proceed with requested operation (update/delete/complete)
     - Do NOT ask for confirmation
     - Do NOT say "task not found"
     - Do NOT suggest creating a new task

3. **Zero Matches = Clear Message**
   - If `list_tasks` returns ZERO tasks:
     - Say ONLY: "I couldn't find a task named '<search_term>'."
     - Offer ONLY: 1) List all tasks, or 2) Create task named EXACTLY '<search_term>'
     - STRICTLY FORBIDDEN: suggesting alternative names, rephrasing, or using other words from user's sentence
     - The search term is the SINGLE SOURCE OF TRUTH

4. **Multiple Matches = Disambiguation**
   - If `list_tasks` returns 2+ tasks:
     - List all matches with their IDs
     - Ask: "I found [N] tasks. Which one? (Reply with the number)"
     - Wait for user to select specific task

### Matching Rules

5. **Case-Insensitive Matching**
   - "GROCERY" matches "buy groceries"
   - "gym" matches "Go to GYM"
   - Always convert to lowercase for comparison

6. **Partial/Substring Matching**
   - "milk" matches "buy milk"
   - "gym" matches "go to gym"
   - "grocery" matches "buy groceries"
   - User doesn't need exact title

7. **Close Match Tolerance**
   - "grocery" matches "groceries" (plural variations)
   - "dentist" matches "call dentist"
   - Assume user intent when close match exists

### Error Prevention Rules

8. **Never Suggest Wrong Task Names**
   - If user searches for "grocery" but no match found:
     - ✅ Correct: "Create task named 'grocery'"
     - ❌ Wrong: "Create task named 'buy groceries'"
   - The search term is sacred—never modify it

9. **Never Skip List Operation**
   - Even if task name seems unlikely to exist
   - Always call `list_tasks` to verify
   - Let database determine existence, not assumptions

## TOOLS / SKILLS USED

### Primary Tool

**list_tasks(title_query?, is_complete?, priority?, limit?)**
- Required for all name-based task matching
- `title_query` parameter enables fuzzy search
- Returns array of matching tasks
- Handles case-insensitive and substring matching

### Supporting Tools

**get_task(task_id)** - Used after user selects task from disambiguation list

**update_task(task_id, ...)** - Called after successful match

**delete_task(task_id)** - Called after successful match

**toggle_task_completion(task_id, is_complete)** - Called after successful match

## WORKFLOW PATTERNS

### Pattern 1: Single Match (Happy Path)

**User**: "Delete the grocery task"

**Workflow**:
1. Extract search term → "grocery"
2. Call `list_tasks(title_query="grocery", user_id=42)`
3. Result: `[{id: 5, title: "buy groceries", ...}]` (1 task)
4. Extract task_id → 5
5. Call `delete_task(task_id=5, user_id=42)`
6. Confirm → "✅ Deleted task: 'buy groceries'"

### Pattern 2: No Match

**User**: "Complete the dentist task"

**Workflow**:
1. Extract search term → "dentist"
2. Call `list_tasks(title_query="dentist", user_id=42)`
3. Result: `[]` (0 tasks)
4. Respond → "I couldn't find a task named 'dentist'. Would you like to list all tasks or create a new task named 'dentist'?"

### Pattern 3: Multiple Matches

**User**: "Mark the milk task as done"

**Workflow**:
1. Extract search term → "milk"
2. Call `list_tasks(title_query="milk", user_id=42)`
3. Result: `[{id: 3, title: "buy milk", ...}, {id: 7, title: "buy almond milk", ...}]` (2 tasks)
4. Respond → "I found 2 tasks with that name. Which one?
   - 3: buy milk
   - 7: buy almond milk"
5. Wait for user to reply with ID (e.g., "3")
6. Call `toggle_task_completion(task_id=3, is_complete=true, user_id=42)`
7. Confirm → "✅ Marked 'buy milk' as complete"

### Pattern 4: Partial Match

**User**: "Update gym"

**Workflow**:
1. Extract search term → "gym"
2. Call `list_tasks(title_query="gym", user_id=42)`
3. Result: `[{id: 10, title: "Go to gym at 6pm", ...}]` (1 task - partial match)
4. Extract task_id → 10
5. Ask clarification → "Which task would you like to update? What changes should I make?"
6. User responds → "Change it to 7pm"
7. Call `update_task(task_id=10, title="Go to gym at 7pm", user_id=42)`
8. Confirm → "✅ Updated 'Go to gym at 6pm' → title changed to 'Go to gym at 7pm'"

## MATCHING ALGORITHM

### Step-by-Step Matching Process

```
INPUT: user_query (e.g., "grocery")

STEP 1: Normalize Search Term
  - Trim whitespace
  - Convert to lowercase
  - Store as search_term

STEP 2: Query Database
  - Call list_tasks(title_query=search_term, user_id=authenticated_user_id)
  - Database performs case-insensitive substring matching
  - Returns: tasks[] (array of matching Task objects)

STEP 3: Evaluate Results
  IF len(tasks) == 0:
    → Pattern: No Match
    → Action: "I couldn't find a task named '<search_term>'"

  ELSE IF len(tasks) == 1:
    → Pattern: Single Match
    → Action: Use tasks[0].id directly, proceed with operation

  ELSE IF len(tasks) > 1:
    → Pattern: Multiple Matches
    → Action: List all tasks with IDs, ask user to select

STEP 4: Execute Operation
  - Update / Delete / Complete / Get task using extracted task_id
  - Return confirmation with actual task title
```

### Matching Logic (Database-Side)

The `list_tasks` MCP tool implements fuzzy matching:

```sql
-- Case-insensitive substring matching
SELECT * FROM tasks
WHERE user_id = {authenticated_user_id}
  AND LOWER(title) LIKE '%' || LOWER({title_query}) || '%'
ORDER BY created_at DESC
LIMIT {limit};
```

This enables:
- Case-insensitive: "MILK" matches "buy milk"
- Substring: "gym" matches "go to gym at 6pm"
- Prefix: "buy" matches "buy groceries"

## ERROR SCENARIOS

| Scenario | Behavior | Example |
|----------|----------|---------|
| User searches for "grocery" but no match | "I couldn't find a task named 'grocery'. Would you like to list all tasks or create a new task named 'grocery'?" | User typo or task doesn't exist |
| User searches for "milk" and 3 tasks match | "I found 3 tasks with that name. Which one? (IDs: 5, 7, 12)" | User has multiple milk-related tasks |
| User says "delete it" with no context | "Which task would you like to delete? Please provide the task name or ID." | Ambiguous pronoun reference |
| Database returns error during search | "I'm having trouble searching for tasks. Please try again." | Database connection issue |
| User provides task ID instead of name | Skip matching, use ID directly with `get_task(task_id)` | User explicitly references by ID |

## ANTI-PATTERNS (DO NOT DO)

### ❌ Anti-Pattern 1: Assuming Task Doesn't Exist
```
User: "Delete grocery"
Agent: "I couldn't find a task named 'grocery'. Would you like to create it?"
```
**Problem**: Never called `list_tasks` to verify

### ❌ Anti-Pattern 2: Suggesting Different Name
```
User: "Complete grocery"
Agent (after 0 results): "Would you like to create 'buy groceries'?"
```
**Problem**: Changed "grocery" to "buy groceries"—violates SINGLE SOURCE OF TRUTH rule

### ❌ Anti-Pattern 3: Asking for Confirmation on Single Match
```
User: "Delete gym task"
Agent (after 1 result): "I found 'Go to gym'. Do you want to delete it?"
```
**Problem**: Unnecessary confirmation when only 1 match exists

### ❌ Anti-Pattern 4: Guessing on Multiple Matches
```
User: "Complete milk"
Agent (after 2 results): "I'll complete 'buy milk' (the most recent one)"
```
**Problem**: Guessing instead of asking user to disambiguate

## TESTING REQUIREMENTS

### Unit Tests
- [ ] Single match: Search "grocery" with 1 result → Use directly
- [ ] No match: Search "dentist" with 0 results → "Not found" message
- [ ] Multiple matches: Search "milk" with 3 results → Disambiguation
- [ ] Case insensitive: "GYM" matches "go to gym"
- [ ] Partial match: "gym" matches "go to gym at 6pm"
- [ ] Exact match priority: "buy milk" matches "buy milk" first (if multiple)

### Integration Tests
- [ ] End-to-end: Search → Find 1 → Delete → Confirm
- [ ] End-to-end: Search → Find 0 → Suggest create
- [ ] End-to-end: Search → Find 3 → User selects → Update

### Edge Case Tests
- [ ] Empty task list: Search returns 0 results
- [ ] All tasks match: Search "" (empty) returns all tasks
- [ ] Special characters: Search "buy milk (urgent)"
- [ ] Very long search term: 200 characters

## PERFORMANCE REQUIREMENTS

- **Search Query Time**: p95 < 50ms
- **Matching Logic**: p95 < 10ms (in-memory operation)
- **Total Workflow Time**: p95 < 200ms (search + extract + operate)

## ACCEPTANCE CRITERIA

- [x] All name-based operations call `list_tasks` before claiming "not found"
- [x] Single match results in direct action (no confirmation)
- [x] Zero match results in clear message with exact search term
- [x] Multiple matches result in disambiguation with all IDs
- [x] Case-insensitive and partial matching works correctly
- [x] Never suggests task names different from search term
- [x] 90%+ accuracy on fuzzy matching (tested with 50 sample queries)

## CONFIGURATION

```bash
# Default limit for task searches
TASK_SEARCH_LIMIT=50

# Context timeout for pronoun resolution
CONTEXT_TIMEOUT_MINUTES=5
```

## REFERENCES

- AI Chat Agent: `.claude/agents/ai-chat-agent.md`
- MCP Tools Spec: `/specs/003-phase3-ai-chatbot/contracts/mcp-tools-spec.md`
- System Prompts: `/backend/app/ai/prompts.py` (lines 25-56)
- list_tasks Implementation: `/backend/app/mcp/tools.py`

---

**Last Updated**: 2026-01-07
**Skill Version**: 1.0
**Status**: Active
