from pydantic import BaseModel, Field
from datetime import datetime


class PostBase(BaseModel):
    title: str = Field(max_length=100)
    content: str


class PostCreate(PostBase):
    pass


class PostUpdate(PostBase):
    title: str | None = None
    content: str | None = None


class PostResponse(PostBase):
    id: int
    author_id: int
    created_at: datetime
    updated_at: datetime | None = None

    class Config:
        from_attributes = True