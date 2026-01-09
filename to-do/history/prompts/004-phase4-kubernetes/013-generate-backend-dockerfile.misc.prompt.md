---
id: 013
title: Generate Backend Dockerfile
stage: misc
date: 2026-01-08
surface: agent
model: claude-sonnet-4-5
feature: 004-phase4-kubernetes
branch: 003-phase3-ai-chatbot
user: system
command: /sp.implement
labels: ["docker", "backend", "fastapi", "python", "containerization"]
links:
  spec: /specs/004-phase4-kubernetes/plan.md
  ticket: null
  adr: null
  pr: null
files:
  - backend/Dockerfile
  - backend/.dockerignore
tests:
  - docker build -t todo-backend:latest ./backend
---

## Prompt

Generate a production-ready, multi-stage Dockerfile for FastAPI backend application with the following requirements:
- Multi-stage build to minimize final image size
- Python 3.11 slim base image
- Virtual environment for dependency isolation
- Non-root user for security
- Health check endpoint
- Optimized layer caching
- uvicorn with 2 workers

## Response snapshot

Created AI-generated Dockerfile with following features:

**Stage 1 - Builder**:
- Python 3.11 slim base
- Install build dependencies (gcc, libpq-dev)
- Create virtual environment (/opt/venv)
- Install Python dependencies from requirements.txt

**Stage 2 - Runner (Production)**:
- Python 3.11 slim runtime image
- Install runtime dependencies only (libpq5)
- Copy virtual environment from builder stage
- Non-root user (appuser with UID 1001)
- Copy application code with proper ownership
- Health check on /health endpoint
- Expose port 8000
- Run uvicorn with 2 workers

**Additional Changes**:
- Created .dockerignore to exclude venv, tests, and development files
- Set PYTHONUNBUFFERED and PYTHONDONTWRITEBYTECODE for optimal Python runtime

**Image Size Target**: <200MB (from plan.md)

## Outcome

- ✅ Impact: Production-ready backend Dockerfile created using AI-generated best practices
- 🧪 Tests: Pending - requires `docker build -t todo-backend:latest ./backend`
- 📁 Files: backend/Dockerfile, backend/.dockerignore
- 🔁 Next prompts: Test image builds, scan for vulnerabilities
- 🧠 Reflection: Multi-stage build with virtual environment ensures minimal image size and security
