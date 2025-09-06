from fastapi import APIRouter, status
from .schema import PostCreate, PostUpdate, PostResponse
from ..auth.service import CurrentUser
from  ..database import DbSession
from . import service


router = APIRouter(prefix="/posts", tags=["posts"])


@router.get("/", status_code=status.HTTP_200_OK, response_model=list[PostResponse])
async def read_all_posts(db: DbSession, current_user: CurrentUser):
    return await service.read_all_posts(db, current_user.user_id)


@router.get("/{post_id}", status_code=status.HTTP_200_OK, response_model=PostResponse)
async def read_one_post(post_id: int, db: DbSession, current_user: CurrentUser):
    return await service.read_one_post(post_id, db, current_user.user_id)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=PostResponse)
async def create_post(post_data: PostCreate, db: DbSession, current_user: CurrentUser):
    return await service.create_post(post_data, db, current_user.user_id)


@router.put("/{post_id}/edit", status_code=status.HTTP_204_NO_CONTENT)
async def edit_post(post_id, post_update: PostUpdate, db: DbSession, current_user: CurrentUser):
    return await service.edit_post(post_id, post_update, db, current_user.user_id)


@router.delete("/{post_id}/delete", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(post_id: int, db: DbSession, current_user: CurrentUser):
    return await service.delete_post(post_id, current_user.user_id, db)