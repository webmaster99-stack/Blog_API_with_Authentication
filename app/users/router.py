from fastapi import APIRouter, status
from .schema import UserResponse, PasswordChange
from ..auth.service import CurrentUser
from ..database import DbSession
from . import service

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", status_code=status.HTTP_200_OK, response_model= UserResponse)
async def get_current_user(current_user: CurrentUser, db: DbSession):
    return await service.get_user_by_id(db, current_user.user_id)


@router.put("/change-password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(db: DbSession, current_user: CurrentUser, password_change: PasswordChange):
    return await service.change_password(db, current_user.user_id, password_change)
