# FastAPI Apps Requirements

## Overview
Create **2 FastAPI applications** using **uv** as the Python project/package manager.

## Tech Stack
- **Python:** 3.13+
- **Runtime/Package Manager:** uv
- **Framework:** FastAPI
- **Typing:** Full use of Python typing (type hints throughout)
- **Style:** Minimalistic, in-memory (no database)

## Apps

### App 1
- **Name:** TBD
- **Purpose:** TBD

### App 2
- **Name:** TBD
- **Purpose:** TBD

## Ops Per Project

### Scaffold
```bash
uv init <app-name>
cd <app-name>
uv add fastapi
uv add uvicorn[standard]
```

### Run
```bash
uv run fastapi dev main.py
```

### Dependencies
```bash
uv add <package>
uv add --dev <package>
uv remove <package>
uv sync
uv lock
```

### Run Commands
```bash
uv run <command>
```

## Constraints
- No database — all data in-memory (dicts/lists)
- Use Python 3.13+ features
- Full typing (type hints, TypedDict, generics, etc.)
- Keep it minimalistic — no over-engineering

## Status
- [ ] Define app purposes and names
- [ ] Scaffold App 1
- [ ] Scaffold App 2
- [ ] Implement features
