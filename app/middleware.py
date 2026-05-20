from fastapi import Request
from fastapi.responses import JSONResponse

from app.errors import AppError
from app.logging import get_logger

log = get_logger(__name__)


async def app_error_handler(request: Request, exc: Exception) -> JSONResponse:
    # The handler is registered for AppError; FastAPI types the param as Exception.
    assert isinstance(exc, AppError)
    log.warning(
        "app_error",
        code=exc.code,
        message=exc.message,
        path=request.url.path,
        method=request.method,
    )
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": {"code": exc.code, "message": exc.message}},
    )
