---
id: 012
title: Generate Frontend Dockerfile
stage: misc
date: 2026-01-08
surface: agent
model: claude-sonnet-4-5
feature: 004-phase4-kubernetes
branch: 003-phase3-ai-chatbot
user: system
command: /sp.implement
labels: ["docker", "frontend", "nextjs", "containerization"]
links:
  spec: /specs/004-phase4-kubernetes/plan.md
  ticket: null
  adr: null
  pr: null
files:
  - frontend/Dockerfile
  - frontend/.dockerignore
  - frontend/next.config.js
tests:
  - docker build -t todo-frontend:latest ./frontend
---

## Prompt

Generate a production-ready, multi-stage Dockerfile for Next.js 16 frontend application with the following requirements:
- Multi-stage build to minimize final image size
- Node.js 20 Alpine base image
- Standalone output mode for optimized production builds
- Non-root user for security
- Health check endpoint
- Optimized layer caching

## Response snapshot

Created AI-generated Dockerfile with following features:

**Stage 1 - Dependencies**:
- Node.js 20 Alpine base
- Install production dependencies only
- Clean npm cache

**Stage 2 - Builder**:
- Build Next.js application
- Enable standalone output mode
- Set production environment variables

**Stage 3 - Runner (Production)**:
- Minimal runtime image
- Non-root user (nextjs:nodejs with UID 1001)
- Copy built standalone application
- Health check on port 3000
- Expose port 3000

**Additional Changes**:
- Updated next.config.js to enable standalone output mode
- Created .dockerignore to exclude unnecessary files
- Configured environment-based API URL proxy

**Image Size Target**: <150MB (from plan.md)

## Outcome

- ✅ Impact: Production-ready frontend Dockerfile created using AI-generated best practices
- 🧪 Tests: Pending - requires `docker build -t todo-frontend:latest ./frontend`
- 📁 Files: frontend/Dockerfile, frontend/.dockerignore, frontend/next.config.js
- 🔁 Next prompts: Generate backend Dockerfile, test image builds
- 🧠 Reflection: Multi-stage build ensures minimal image size and security through non-root user
