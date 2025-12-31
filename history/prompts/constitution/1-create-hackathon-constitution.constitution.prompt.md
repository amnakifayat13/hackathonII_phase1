---
id: 1
title: Create Hackathon Constitution
stage: constitution
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: sp.constitution
labels: [constitution, hackathon, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```text
You are a senior Python systems engineer working under Spec-Kit Plus.

Your task is to build Phase I of a hackathon project with the following strict constitution:

PROJECT:
In-Memory Python Console Application

STACK:
- Python 3.11+
- uv for project & dependency management
- Console / CLI only

MANDATORY RULES:
- NO database
- NO file persistence
- NO web frameworks
- ALL data must live in memory only
- Use clean, modular architecture
- Project must be created using `uv init`

ARCHITECTURE:
- core/        → business logic
- services/    → in-memory state managers
- cli/         → terminal interaction layer
- main.py      → application entry point

BEHAVIOR:
- App should initialize in-memory state at runtime
- Accept user commands via console
- Modify and display in-memory data
- All data must be destroyed on exit

QUALITY STANDARDS:
- Type hints required
- Clear function boundaries
- Readable, production-ready code
- Extensible for future phases

DELIVERABLE:
- Complete project structure
- Explanation of architecture
- Commands to run the app using uv

IMPORTANT:
Do NOT add any persistence, database, or UI.
Do NOT simplify the architecture.
Follow the constitution strictly.
```

## Response snapshot

Updated the constitution file with project-specific principles for the hackathon project, including in-memory architecture requirements, console-only interface, clean architecture patterns, type safety, Python 3.11+/uv dependency management, and no simplification of architecture requirements.

## Outcome

- ✅ Impact: Constitution file updated with specific hackathon project requirements
- 🧪 Tests: No tests run
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: Project structure implementation
- 🧠 Reflection: Constitution now properly defines the project constraints

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement project structure