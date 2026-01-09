---
id: 016
title: Add indexes to events table
stage: misc
date: 2026-01-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: 003-phase3-ai-chatbot
branch: 003-phase3-ai-chatbot
user: user
command: Implement Task T-512 ONLY.
labels: [database, migration, alembic, indexes, events]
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

Implement Task T-512 ONLY.

Task:
T-512 – Add indexes to events table.

Rules:
- Modify ONLY backend/alembic/versions/004_phase5_event_driven.py
- Add code ONLY inside upgrade(), AFTER the T-511 section
- Create the following indexes:
  1. (aggregate_type, aggregate_id)
  2. (created_at)
- Attempt to create an index for unprocessed events ONLY if a 'processed' column exists
- If 'processed' does NOT exist, add a TODO comment referencing a future task
- Reference Task ID T-512 in comments
- Do NOT add columns or constraints
- Do NOT modify downgrade() beyond placeholder comments

After completion:
- Explain which indexes were created and why
- Mention whether the unprocessed index was skipped
- Provide verification steps (grep + alembic dry run)
- Stop and wait for approval

## Response snapshot

Implemented T-512 in the `upgrade()` function by adding composite and single-column indexes to the `events` table. Skipped the unprocessed index as the `processed` column was not found, adding a TODO instead.

## Outcome

- ✅ Impact: Optimized event lookup by entity and time. Prepared for future processing logic.
- 🧪 Tests: Syntax verification.
- 📁 Files: backend/alembic/versions/004_phase5_event_driven.py
- 🔁 Next prompts: T-513 Create notifications table.
- 🧠 Reflection: Adhered to conditional logic for the unprocessed index.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
