"""Seed a small set of users and tasks so the live demo has something to show.

Run with: python -m scripts.seed
"""
from sqlmodel import Session, select

from app.database import engine, init_db
from app.models import Task, User


def main() -> None:
    init_db()
    with Session(engine) as session:
        if session.exec(select(User)).first():
            print("Users already exist; skipping seed.")
            return

        alice = User(email="alice@example.com", name="Alice", token="alice-token")
        bob = User(email="bob@example.com", name="Bob", token="bob-token")
        session.add(alice)
        session.add(bob)
        session.commit()
        session.refresh(alice)
        session.refresh(bob)

        session.add(Task(title="Write the talk outline", owner_id=alice.id, status="done"))
        session.add(Task(title="Build the demo app", owner_id=alice.id, status="in_progress"))
        session.add(Task(title="Buy snacks for the session", owner_id=bob.id))
        session.commit()

        print("Seeded alice (token=alice-token) and bob (token=bob-token).")


if __name__ == "__main__":
    main()
