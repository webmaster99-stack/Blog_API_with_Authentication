from datetime import datetime, timezone
from fastapi import status, HTTPException
from .schema import PostCreate, PostResponse, PostUpdate
from app.models.post import Post
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete


async def read_all_posts(db: AsyncSession, user_id: int) -> list[PostResponse]:
    try:
        posts = (await db.scalars(select(Post).where(Post.author_id == user_id))).all()
        return posts

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching post for user with id {user_id}. Error: {str(e)}"
        )


async def read_one_post(post_id: int, db: AsyncSession, user_id: int) -> Post:
    try:
        post = (await db.scalars(select(Post).filter((Post.id == post_id) & (Post.author_id == user_id)))).first()

        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Post not found"
            )

        return post

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch post with id {post_id} for user with id {user_id}. Error: {str(e)}"
        )


async def create_post(post_data: PostCreate, db: AsyncSession, user_id: int) -> Post:
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail= "Unauthorized."
            )

        new_post = Post(
            title=post_data.title,
            content=post_data.content,
            author_id=user_id
        )

        db.add(new_post)
        await db.commit()

        return new_post

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to crate post for user with id {user_id}. Error: {str(e)}"
        )


async def edit_post(post_id: int, post_update: PostUpdate, db: AsyncSession, user_id) -> None:
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Unauthorized."
            )

        result = await db.execute(select(Post).filter_by(id=post_id, author_id=user_id))
        post = result.scalar_one_or_none()

        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Post not found."
            )

        update_data = post_update.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(post, key, value)

        post.updated_at = datetime.now(timezone.utc)

        await db.commit()
        await db.refresh(post)

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to edit post with id {post_id} for user with id {user_id}. Error: {str(e)}"
        )


async def delete_post(post_id: int, user_id: int, db: AsyncSession) -> None:
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Unauthorized"
            )

        result = await db.execute(select(Post).filter_by(id=post_id, author_id=user_id))
        post = result.scalar_one_or_none()

        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Post not found."
            )

        await db.execute(delete(Post).filter_by(id=post_id, author_id=user_id))
        await db.commit()

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete post with id {post_id} for user with id {user_id}. Error: {str(e)}"
        )


