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

str_100 = Annotated[str, mapped_column(
    String(length=100),
    nullable=False
)]


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int_pk]
    author_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    title: Mapped[str_100]
    content: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now(timezone.utc)
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=None
    )