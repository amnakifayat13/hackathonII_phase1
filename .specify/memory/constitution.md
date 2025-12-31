<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.0.1
- Modified principles: None
- Added sections: Virtual Environment Requirements
- Removed sections: None
- Templates requiring updates: ✅ All templates updated
- Follow-up TODOs: None
-->

# Hackathon2 Phase I Constitution

## Core Principles

### In-Memory Architecture
All data must live in memory only; no database, file persistence, or external storage systems. Application state is destroyed on exit. Data management occurs exclusively through in-memory structures and Python objects.

### Console-Only Interface
Application must be CLI-only with terminal interaction as the sole user interface. No web frameworks, GUIs, or UI components allowed. All input/output occurs through console commands and responses.

### Clean Architecture (NON-NEGOTIABLE)
Maintain clear separation of concerns with modular architecture: core/ for business logic, services/ for in-memory state management, cli/ for terminal interaction, main.py as entry point. Each layer has distinct responsibilities with proper abstractions.

### Type Safety
All code must include type hints for functions, methods, and variables. Static type checking compliance required. Use typing module for complex type annotations and maintain production-ready code quality.

### Python 3.11+ and uv Dependency Management
Use Python 3.11+ exclusively with uv for project and dependency management. Project must be created using `uv init`. All dependencies managed through pyproject.toml.

### No Simplification of Architecture
Architecture must follow the specified structure (core/, services/, cli/, main.py) without simplification. Each layer must be implemented with proper abstractions and clear function boundaries.

## Technology Stack Requirements

The project must use:
- Python 3.11+ runtime
- uv for dependency and project management
- Console/CLI interface only
- In-memory data structures only
- No external frameworks beyond standard library and uv-managed dependencies

## Virtual Environment Requirements

- Virtual environment must be created using `uv venv` command
- Virtual environment must be activated before running the application
- Activation command: `source .venv/bin/activate` (Linux/Mac) or `source .venv\Scripts\activate` (Windows)
- Dependencies installed via `uv sync` or `uv pip install`

## Development Workflow

- Project initialized with `uv init`
- Virtual environment created and activated using `uv venv` and activation command
- Code follows PEP 8 style guidelines
- Functions have clear boundaries and single responsibilities
- Type hints required for all public interfaces
- Code is readable, production-ready, and extensible for future phases
- No persistence, database, or UI components added at any time

## Governance

This constitution defines mandatory rules for the hackathon project. All code must comply with these principles. Architecture cannot be simplified or modified from the specified structure. No database, file persistence, or web frameworks may be introduced. All data must remain in-memory only.

**Version**: 1.0.1 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
