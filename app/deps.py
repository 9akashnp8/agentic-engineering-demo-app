from typing import Generator

from fastapi import Depends, Header
from sqlmodel import Session, select

from app.database import session_factory
from app.errors import InvalidCredentials
from app.models import User


def get_db() -> Generator[Session, None, None]:
    with session_factory() as session:
        yield session


def current_user(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> User:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise InvalidCredentials("Missing bearer token")
    token = authorization.split(" ", 1)[1].strip()
    user = db.exec(select(User).where(User.token == token)).first()
    if user is None:
        raise InvalidCredentials("Unknown token")
    return user
