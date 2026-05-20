---
name: add-endpoint
description: Use this skill when adding a new HTTP endpoint to the TaskBoard FastAPI backend. Covers the four-file structure (schema, router, service, test), the error envelope, the auth dependency, and the test conventions. Trigger whenever the user asks to add a route, endpoint, API, or "expose X via HTTP".
---

# Adding a new endpoint to TaskBoard

Endpoints in this project always touch four files in this order. Do not deviate
from this structure — it is what the reviewer subagent and the rest of the team
expect to see.

## 1. Schema — `app/schemas/<resource>.py`

Define request and response models as Pydantic classes. Reuse existing enums
from `app/schemas/`. Apply length limits and enums; never accept unconstrained
free text into the database.

## 2. Service — `app/services/<resource>.py`

The function that does the work. Signature uses keyword-only arguments:

```python
def <verb>_<resource>(
    *,
    <params>,
    current_user: User,
    db: Session,
) -> <Model>:
    ...
```

For any user-owned resource, the **first** check after loading the record is
ownership: `if obj.owner_id != current_user.id: raise NotAuthorized()`.
Raise `AppError` subclasses from `app.errors`, never `HTTPException`.
Log the action with `log.info("<resource>.<verb>", ...)` on success.

## 3. Router — `app/routers/<resource>.py`

Thin. The route declares dependencies (`current_user`, `get_db`), calls the
service, and returns the response model. No business logic. No try/except —
let `AppError` propagate to the middleware.

## 4. Test — `tests/test_<resource>.py`

Every new endpoint requires:

- A happy-path test using the `client` fixture and a user token
- A 404 test for missing resources (where applicable)
- For any user-owned resource: a **cross-user test** verifying that user B
  cannot act on user A's resource (expect 403)
- An input-validation test for at least one constraint

Use the existing fixtures: `client`, `alice_token`, `bob_token`, `alice_task`.

## Template

A new endpoint typically takes ~60 lines across the four files. Reference
`app/services/tasks.py::create_task` as the canonical example.