class AppError(Exception):
    """Base for all application errors. Handled by the error middleware
    and surfaced via the standard `{"error": {"code", "message"}}` envelope.
    """

    code: str = "app_error"
    status_code: int = 500
    message: str = "Application error"

    def __init__(self, message: str | None = None) -> None:
        if message is not None:
            self.message = message
        super().__init__(self.message)


class InvalidCredentials(AppError):
    code = "invalid_credentials"
    status_code = 401
    message = "Invalid or missing credentials"


class NotAuthorized(AppError):
    code = "not_authorized"
    status_code = 403
    message = "Not authorized to perform this action"


class TaskNotFound(AppError):
    code = "task_not_found"
    status_code = 404

    def __init__(self, task_id: int) -> None:
        super().__init__(f"Task {task_id} not found")
