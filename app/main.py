from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db
from app.errors import AppError
from app.logging import configure_logging
from app.middleware import app_error_handler
from app.routers import tasks, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    init_db()
    yield


app = FastAPI(title="TaskBoard", lifespan=lifespan)
app.add_exception_handler(AppError, app_error_handler)
app.include_router(users.router)
app.include_router(tasks.router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
