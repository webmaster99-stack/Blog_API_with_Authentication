from typing import Annotated
from datetime import datetime, timezone
from app.database import Base
from sqlalchemy import Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

int_pk = Annotated[int, mapped_column(
    Integer,
    primary_key=True,
    autoincrement=True,
    index=True
)]

str_255 = Annotated[str, mapped_column(
    String(length=255),
    nullable=False
)]


class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[int_pk]
    author_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    post_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("posts.id"),
        nullable=False
    )

    content: Mapped[str_255]
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now(timezone.utc)
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=None
    )