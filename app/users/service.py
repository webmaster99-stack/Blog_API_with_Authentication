from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from .schema import UserResponse, PasswordChange
from app.models.user import User
from ..auth.service import verify_password, get_password_hash


async def get_user_by_id(db: AsyncSession, user_id: int) -> UserResponse:
    user = (await db.scalars(select(User).where(User.id == user_id))).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user


async def change_password(db: AsyncSession, user_id: int, password_change: PasswordChange) -> None:
    try:
        user = await get_user_by_id(db, user_id)

        if not verify_password(password_change.current_password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid current password provided for user ID: {user_id}"
            )

        if password_change.new_password != password_change.new_password_confirm:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Password mismatch during change attempt for user ID: {user_id}"
            )

        user.hashed_password = get_password_hash(password_change.new_password)
        await db.commit()


    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error during password change for user ID: {user_id}. Error: {str(e)}"
        )
