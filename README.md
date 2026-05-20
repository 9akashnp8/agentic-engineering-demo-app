# TaskBoard

A small FastAPI task tracker used as the demo app for the agentic coding
session.

This is `demo/00-base` — the starting point. Later tags add layers of agent
customization:

| Tag             | Adds                                          |
| --------------- | --------------------------------------------- |
| `demo/00-base`  | The bare app (this commit)                    |
| `demo/01-rules` | `CLAUDE.md` with team conventions             |
| `demo/02-agents`| `.claude/agents/reviewer.md` subagent         |
| `demo/03-skills`| `.claude/skills/add-endpoint/SKILL.md`        |
| `demo/04-hooks` | `.claude/settings.json` + hook scripts        |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Run

```bash
python -m scripts.seed
uvicorn app.main:app --reload
```

Try it:

```bash
# List Alice's tasks
curl -H "Authorization: Bearer alice-token" http://localhost:8000/tasks

# Create one
curl -X POST http://localhost:8000/tasks \
  -H "Authorization: Bearer alice-token" \
  -H "Content-Type: application/json" \
  -d '{"title": "Demo task"}'
```

## Test

```bash
pytest
```

All tests pass.

## Migrations

```bash
alembic upgrade head
alembic revision -m "your change"
```

Existing migration files under `alembic/versions/` are append-only. To change
the schema, generate a new migration — do not edit existing ones.

## A note before you read the code

There is at least one intentional bug in this codebase. The tests pass. The
code looks ordinary. Finding it without specific guidance is part of the
demo's point. If you spot it, please don't spoil it in the session.
