---
name: python-fastapi-standards
description: My personal FastAPI/Python backend conventions. Applies across all my FastAPI projects (Movie Battle, Afri-Verify, personal APIs) — layout, schemas, error handling, and typing style.
---

## Project layout

```
app/
├── main.py          # FastAPI() instance + router includes only
├── core/            # config.py (pydantic Settings), security.py
├── db/               # session.py, base.py
├── models/          # SQLAlchemy models, one file per domain concept
├── schemas/          # Pydantic request/response models
├── routers/           # one file per resource, thin — delegate to services/
└── services/          # business logic, framework-agnostic where possible
```

## Conventions

- Every endpoint has an explicit Pydantic `response_model`. Never return raw SQLAlchemy objects or ad-hoc dicts.
- Type hints everywhere, including internal service functions — not just endpoint signatures.
- Config via `pydantic-settings`, loaded once through a cached `get_settings()`. Never scatter `os.environ.get()` through the code.
- DB sessions via a `Depends(get_db)` generator, never a global session object.
- Errors: raise `HTTPException` only inside routers. Services raise custom exceptions (e.g. `MovieNotFoundError`); routers translate them to HTTP status codes. This keeps services testable without FastAPI in the loop.

## Testing

pytest, with a separate test database or SQLite in-memory for pure service unit tests. Every service function gets at least one test before a feature counts as "done" — this is a personal bar, independent of what any given project technically requires.
