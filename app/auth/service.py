from datetime import datetime, timezone, timedelta
from typing import Annotated
from fastapi import Depends, HTTPException, status
from passlib.context import CryptContext
import jwt
from jwt import PyJWTError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from . import schema
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from dotenv import load_dotenv
import os

from .schema import TokenData, RegisterUserRequest, Token

load_dotenv()

SECRET = os.getenv("SESSION_SECRET")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRES_MINUTES = 30

oauth2_bearer = OAuth2PasswordBearer(tokenUrl="/auth/token")
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt_context.verify(plain_password, hashed_password)


def get_password_hash(plan_password: str) -> str:
    return bcrypt_context.hash(plan_password)


async def authenticate_user(email: str, password: str, db: AsyncSession) -> User:
    user = (await db.scalars(select(User).where(User.email == email))).first()

    if not user or not verify_password(password, user.hased_password):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    return user


def create_access_token(email: str, user_id: int, expires_delta: timedelta) -> str:
    encode = {
        "sub": email,
        "id": user_id,
        "exp": datetime.now(timezone.utc) + expires_delta
    }

    return jwt.encode(encode, SECRET, algorithm=ALGORITHM)


def verify_token(token: str) -> TokenData:
    try:
        payload = jwt.decode(token, SECRET, algorithms=[ALGORITHM])
        user_id: int = payload.get('id')
        return schema.TokenData(user_id=user_id)

    except PyJWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token verification failed"
        )


async def register_user(db: AsyncSession, register_user_request: RegisterUserRequest) -> None:
    try:
        new_user = User(
            email=register_user_request.email,
            username=register_user_request.username,
            hashed_password=get_password_hash(register_user_request.password)
        )

        db.add(new_user)
        await db.commit()


    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Failed to register user: {register_user_request.email}."
        )


def get_current_user(token: Annotated[str, Depends(oauth2_bearer)]) -> TokenData:
    return verify_token(token)


CurrentUser = Annotated[TokenData, Depends(get_current_user)]


async def login_for_access_token(
        form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
        db: AsyncSession
) -> Token:
    user = await authenticate_user(form_data.username, form_data.password, db)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail= "User authentication failed"
        )

    token = create_access_token(
        user.email,
        user.id,
        timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTES)
    )

    return Token(access_token=token, token_type="bearer")