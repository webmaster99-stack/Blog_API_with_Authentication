from typing import Annotated
from fastapi import APIRouter, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.database import DbSession
from .schema import RegisterUserRequest, Token
from . import service


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(db: DbSession, register_user_request: RegisterUserRequest):
    return await service.register_user(db, register_user_request)


@router.post("/token", status_code=status.HTTP_200_OK , response_model=Token)
async def login_for_access_token(
        form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
        db: DbSession
):
    return service.login_for_access_token(form_data, db)


