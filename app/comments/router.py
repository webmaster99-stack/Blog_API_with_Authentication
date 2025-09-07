from fastapi import APIRouter, status
from .schema import CommentCreate, CommentUpdate, CommentResponse
from app.database import DbSession
from ..auth.service import CurrentUser
from . import service


router = APIRouter(prefix="/comments", tags=["comments"])


@router.get("/", status_code=status.HTTP_200_OK, response_model=list[CommentResponse])
async def read_all_comments(db: DbSession):
    return await service.read_all_comments(db)


@router.get("/{post_id}/all", status_code=status.HTTP_200_OK, response_model=list[CommentResponse])
async def read_all_comments_for_post(post_id: int, db: DbSession):
    return await service.read_all_comments_for_post(post_id, db)


@router.get("/{comment_id}", status_code=status.HTTP_200_OK, response_model=CommentResponse)
async def read_comment_by_id(comment_id: int, db: DbSession):
    return await service.read_comment_by_id(comment_id, db)


@router.post("/{post_id}", status_code=status.HTTP_201_CREATED, response_model=CommentResponse)
async def create_comment(post_id: int, comment_data: CommentCreate, db: DbSession, current_user: CurrentUser):
    return await service.create_comment_for_post(post_id, comment_data, db, current_user.user_id)


@router.put("/{comment_id}/edit", status_code=status.HTTP_204_NO_CONTENT)
async def edit_comment(comment_id: int, comment_data: CommentUpdate, db: DbSession, current_user: CurrentUser):
    return await service.edit_comment(comment_id, comment_data, db, current_user.user_id)


@router.delete("/{comment_id}/delete", status_code=status.HTTP_204_NO_CONTENT)
async def delete_comment(comment_id: int, db: DbSession, current_user: CurrentUser):
    return await service.delete_comment(comment_id, db, current_user.user_id)

