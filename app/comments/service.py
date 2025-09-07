from datetime import datetime, timezone
from typing import Sequence
from fastapi import HTTPException, status
from .schema import CommentCreate, CommentUpdate
from app.models.comment import Comment
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession


async def read_all_comments(db: AsyncSession) -> Sequence[Comment]:
    try:
        comments = (await db.scalars(select(Comment))).all()
        return comments

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch comments. Error: {str(e)}"
        )


async def read_all_comments_for_post(post_id, db: AsyncSession) -> Sequence[Comment]:
    try:
        comments = (await db.scalars(select(Comment).where(Comment.post_id == post_id))).all()
        return comments

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch comments for post with id {post_id}. Error: {str(e)}"
        )


async def read_comment_by_id(comment_id: int, db: AsyncSession) -> Comment:
    try:
        comment = (await db.scalars(select(Comment).where(Comment.id == comment_id))).first()

        if not comment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Comment not found."
            )

        return comment

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch comment with id {comment_id}. Error: {str(e)}"
        )


async def create_comment_for_post(post_id: int, comment_data: CommentCreate, db: AsyncSession, user_id: int) -> Comment:
    try:
        new_comment = Comment(comment_data.model_dump())

        new_comment.post_id = post_id
        new_comment.author_id = user_id
        new_comment.created_at = datetime.now(timezone.utc)
        new_comment.updated_at = None

        db.add(new_comment)
        await db.commit()

        return new_comment

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create a comment for post with id {post_id}. Error: {str(e)}"
        )


async def edit_comment(comment_id: int, comment_update: CommentUpdate, db: AsyncSession, user_id) -> None:
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Unauthorized"
            )

        result = await db.execute(select(Comment).filter_by(id= comment_id, author_id=user_id))
        comment = result.scalar_one_or_none()

        if not comment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Comment not found."
            )

        update_data = comment_update.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(comment, key, value)

        comment.updated_at = datetime.now(timezone.utc)

        await db.commit()
        await db.refresh(comment)

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to edit a comment with id {comment_id}. Error: {str(e)}"
        )


async def delete_comment(comment_id: int, db: AsyncSession, user_id: int) -> None:
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Unauthorized"
            )

        result = await db.execute(select(Comment).filter_by(id=comment_id, author_id=user_id))
        comment = result.scalar_one_or_none()

        if not comment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Comment not found."
            )

        await db.execute(delete(Comment).filter_by(id=comment_id, author_id=user_id))
        await db.commit()

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete a comment with id {comment_id}. Error: {str(e)}"
        )
