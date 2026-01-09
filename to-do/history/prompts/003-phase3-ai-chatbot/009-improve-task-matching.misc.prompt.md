---
id: 009
title: Improve task matching behavior
stage: misc
date: 2026-01-06
surface: agent
model: claude-sonnet-4-5-20250929
feature: 003-phase3-ai-chatbot
branch: 003-phase3-ai-chatbot
user: unknown
command: unknown
labels: ["task-matching","prompt","ai"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - backend/app/ai/prompts.py
 - backend/tests/test_chat.py
tests:
 - not-run (pytest not installed in environment)
---

## Prompt

Improve task matching:

- Always call list_tasks before saying a task is missing
- Match task titles case-insensitively
- Use fuzzy / partial matching
- Prefer updating existing tasks over creating new ones
- Only report "not found" if no reasonable match exists

Do not require exact task name matches.

## Response snapshot

- Updated backend/app/ai/prompts.py to require list_tasks before declaring missing tasks, match case-insensitively, use substring matching, and prefer updating existing tasks when ambiguous.
- Added a backend test asserting the system prompt contains the new matching rules.
- Attempted to run backend tests, but pytest is not available in this environment.

## Outcome

- ✅ Impact: AI agent instructions now explicitly enforce list-before-not-found and non-exact matching rules.
- 🧪 Tests: not-run (pytest not installed in environment)
- 📁 Files: updated prompts and added prompt-rule assertion test
- 🔁 Next prompts: install pytest and run backend tests; optionally add deterministic title-search support to MCP tools for stronger guarantees
- 🧠 Reflection: Prompt-only changes improve behavior but remain probabilistic; backend tool support would harden matching.

## Evaluation notes (flywheel)

- Failure modes observed: Environment missing pytest prevented automated verification.
- Graders run and results (PASS/FAIL): not-run
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Add a title_query param to list_tasks and use DB-side case-insensitive contains filtering.
