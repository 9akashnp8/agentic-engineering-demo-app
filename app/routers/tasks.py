from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from app.deps import current_user, get_db
from app.models import User
from app.schemas.task import TaskCreate, TaskOut, TaskUpdate
from app.services import tasks as task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(
    payload: TaskCreate,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
) -> TaskOut:
    task = task_service.create_task(payload=payload, current_user=user, db=db)
    return TaskOut.model_validate(task)


@router.get("", response_model=list[TaskOut])
def list_tasks(
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
) -> list[TaskOut]:
    tasks = task_service.list_tasks(current_user=user, db=db)
    return [TaskOut.model_validate(t) for t in tasks]


@router.get("/{task_id}", response_model=TaskOut)
def get_task(
    task_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
) -> TaskOut:
    task = task_service.get_task(task_id=task_id, current_user=user, db=db)
    return TaskOut.model_validate(task)


@router.patch("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    update: TaskUpdate,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
) -> TaskOut:
    task = task_service.update_task(
        task_id=task_id, update=update, current_user=user, db=db
    )
    return TaskOut.model_validate(task)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
) -> None:
    task_service.delete_task(task_id=task_id, current_user=user, db=db)
