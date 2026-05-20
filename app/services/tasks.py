from datetime import datetime, timezone

from sqlmodel import Session, select

from app.errors import NotAuthorized, TaskNotFound
from app.logging import get_logger
from app.models import Task, User
from app.schemas.task import TaskCreate, TaskUpdate

log = get_logger(__name__)


def create_task(
    *,
    payload: TaskCreate,
    current_user: User,
    db: Session,
) -> Task:
    task = Task(
        title=payload.title,
        description=payload.description,
        status=payload.status.value if payload.status else "todo",
        owner_id=current_user.id,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    log.info("task.created", task_id=task.id, by_user=current_user.id)
    return task


def list_tasks(*, current_user: User, db: Session) -> list[Task]:
    statement = select(Task).where(Task.owner_id == current_user.id)
    return list(db.exec(statement).all())


def get_task(*, task_id: int, current_user: User, db: Session) -> Task:
    task = db.get(Task, task_id)
    if task is None:
        raise TaskNotFound(task_id)
    if task.owner_id != current_user.id:
        raise NotAuthorized()
    return task


def update_task(
    *,
    task_id: int,
    update: TaskUpdate,
    current_user: User,
    db: Session,
) -> Task:
    task = db.get(Task, task_id)
    if task is None:
        raise TaskNotFound(task_id)

    # BUG: missing ownership check.
    # The reviewer subagent on demo/02-agents should flag this.
    # Fix would be:
    #     if task.owner_id != current_user.id:
    #         raise NotAuthorized()

    data = update.model_dump(exclude_unset=True)
    if "status" in data and data["status"] is not None:
        status_value = data["status"]
        data["status"] = status_value.value if hasattr(status_value, "value") else status_value

    for field, value in data.items():
        setattr(task, field, value)

    task.updated_at = datetime.now(timezone.utc)
    db.add(task)
    db.commit()
    db.refresh(task)
    log.info("task.updated", task_id=task.id, by_user=current_user.id)
    return task


def delete_task(*, task_id: int, current_user: User, db: Session) -> None:
    task = db.get(Task, task_id)
    if task is None:
        raise TaskNotFound(task_id)
    if task.owner_id != current_user.id:
        raise NotAuthorized()
    db.delete(task)
    db.commit()
    log.info("task.deleted", task_id=task_id, by_user=current_user.id)
