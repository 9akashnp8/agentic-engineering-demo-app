import os
import tempfile

# Configure the test database BEFORE any app modules are imported.
# The settings object reads env vars at instantiation, so this must happen first.
_test_db_dir = tempfile.mkdtemp(prefix="taskboard-test-")
_test_db_path = os.path.join(_test_db_dir, "test.db")
os.environ["DATABASE_URL"] = f"sqlite:///{_test_db_path}"
os.environ["LOG_LEVEL"] = "WARNING"

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel


@pytest.fixture(autouse=True)
def _reset_db():
    """Drop and recreate all tables before each test."""
    from app import models  # noqa: F401 — register tables on metadata
    from app.database import engine

    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    yield


@pytest.fixture
def db():
    from app.database import engine

    with Session(engine) as session:
        yield session


@pytest.fixture
def client():
    from app.main import app

    return TestClient(app)


@pytest.fixture
def alice(db):
    from app.models import User

    user = User(email="alice@example.com", name="Alice", token="alice-token")
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@pytest.fixture
def bob(db):
    from app.models import User

    user = User(email="bob@example.com", name="Bob", token="bob-token")
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@pytest.fixture
def alice_token(alice):
    return alice.token


@pytest.fixture
def bob_token(bob):
    return bob.token


@pytest.fixture
def alice_task(db, alice):
    from app.models import Task

    task = Task(title="Write the agenda", owner_id=alice.id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task
