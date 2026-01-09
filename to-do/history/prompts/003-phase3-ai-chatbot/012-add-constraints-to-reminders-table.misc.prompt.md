---
id: 012
title: Add constraints to reminders table
stage: misc
date: 2026-01-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: 003-phase3-ai-chatbot
branch: 003-phase3-ai-chatbot
user: user
command: Implement Task T-508 ONLY.
labels: [database, migration, alembic, constraints]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - backend/alembic/versions/004_phase5_event_driven.py
tests:
  - Alembic dry run (check)
---

## Prompt

Implement Task T-508 ONLY.

Task:
T-508 – Add constraints to reminders table.

Rules:
- Modify ONLY backend/alembic/versions/004_phase5_event_driven.py
- Add code ONLY inside upgrade(), AFTER the T-507 section
- Add ONLY the following:
  1. CHECK constraint for status (pending, fired, cancelled)
  2. Foreign key: reminders.task_id → tasks.id (ON DELETE CASCADE)
  3. Foreign key: reminders.user_id → users.id (ON DELETE CASCADE)
- Use explicit constraint names (ck_*, fk_*)
- Reference Task ID T-508 in comments
- Do NOT add indexes
- Do NOT modify downgrade() beyond placeholder comments

After completion:
- Explain each constraint
- Provide verification steps (syntax + alembic dry run)
- Stop and wait for approval

## Response snapshot

Implemented T-508 constraints in the `upgrade()` function of the migration file. Added a CHECK constraint for the `status` column and two foreign key constraints with `ON DELETE CASCADE` for `task_id` and `user_id`.

## Outcome

- ✅ Impact: Ensured data integrity for the reminders table by enforcing valid statuses and linking to tasks and users with cascading deletes.
- 🧪 Tests: Syntax check and conceptual verification of Alembic commands.
- 📁 Files: backend/alembic/versions/004_phase5_event_driven.py
- 🔁 Next prompts: T-509 indexes implementation.
- 🧠 Reflection: Followed strict constraints on file modification and placement.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
