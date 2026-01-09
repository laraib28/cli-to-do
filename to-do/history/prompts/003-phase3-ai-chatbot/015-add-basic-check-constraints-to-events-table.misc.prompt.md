---
id: 015
title: Add basic CHECK constraints to events table
stage: misc
date: 2026-01-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: 003-phase3-ai-chatbot
branch: 003-phase3-ai-chatbot
user: user
command: Implement Task T-511 ONLY.
labels: [database, migration, alembic, constraints, events]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - backend/alembic/versions/004_phase5_event_driven.py
tests:
  - Syntax check
  - Alembic dry run (conceptual)
---

## Prompt

Implement Task T-511 ONLY.

Task:
T-511 – Add basic CHECK constraints to events table.

Rules:
- Modify ONLY backend/alembic/versions/004_phase5_event_driven.py
- Add code ONLY inside upgrade(), AFTER the T-510 section
- Add CHECK constraints to ensure:
  - event_type is non-empty
  - aggregate_type is non-empty
- Use explicit constraint names (ck_events_*)
- Do NOT add indexes or foreign keys
- Reference Task ID T-511 in comments
- Do NOT modify downgrade() beyond placeholder comments

After completion:
- Explain each constraint
- Provide verification steps (syntax + alembic dry run)
- Stop and wait for approval

## Response snapshot

Implemented T-511 in the `upgrade()` function by adding two `CHECK` constraints to the `events` table to ensure that `event_type` and `aggregate_type` are not empty strings.

## Outcome

- ✅ Impact: Improved data quality by preventing empty strings in critical classification columns of the `events` table.
- 🧪 Tests: Syntax verification.
- 📁 Files: backend/alembic/versions/004_phase5_event_driven.py
- 🔁 Next prompts: T-512 Create notifications table.
- 🧠 Reflection: Maintained strict focus on specific column constraints as requested.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
