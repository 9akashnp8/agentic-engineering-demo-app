from fastapi import APIRouter, Depends

from app.deps import current_user
from app.models import User
from app.schemas.user import UserOut

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserOut)
def get_me(user: User = Depends(current_user)) -> UserOut:
    return UserOut.model_validate(user)
