# TaskBoard Backend

A small FastAPI service for managing tasks. Single-tenant, header auth.

## Conventions
- Python 3.11+, type hints required on all functions
- Format with `ruff format`; lint with `ruff check`
- Max line length 100
- Use `structlog` via `app.logging.get_logger(__name__)` — never `print`
- All times stored as UTC; convert at the edge

## API patterns
- Request/response schemas live in `app/schemas/`, one file per resource
- Routes in `app/routers/`, business logic in `app/services/`
- Errors raised as `AppError` subclasses; handled by middleware into
  the standard envelope: `{"error": {"code": str, "message": str}}`
- Every new endpoint requires a test in `tests/` using the `client` fixture

## Auth
- All task routes require `current_user` dependency
- Users can only access tasks where `task.owner_id == current_user.id`
- Authorization check happens in the service layer, not the route

## Never
- Add new top-level dependencies without asking
- Suppress warnings or skip tests
- Bypass the error envelope with raw `HTTPException`