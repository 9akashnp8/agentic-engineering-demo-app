from sqlmodel import Session, SQLModel, create_engine

from app.config import settings

connect_args: dict[str, object] = {}
if settings.database_url.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(settings.database_url, connect_args=connect_args, echo=False)


def init_db() -> None:
    """Create tables. Used at startup and by the seed script.

    In production this is replaced by Alembic migrations.
    """
    SQLModel.metadata.create_all(engine)


def session_factory() -> Session:
    return Session(engine)
