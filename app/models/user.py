from typing import Annotated
from datetime import datetime, timezone
from app.database import Base
from sqlalchemy import Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

int_pk = Annotated[int, mapped_column(
    Integer,
    primary_key=True,
    autoincrement=True,
    index=True
)]

str_100 = Annotated[str, mapped_column(
    String(length=100),
    unique=True,
    index=True,
    nullable=False
)]

str_255 = Annotated[str, mapped_column(
    String(length=255),
    unique=True,
    index=True,
    nullable=False
)]


class User(Base):
    __tablename__ = "users"

    id: Mapped[int_pk]
    username: Mapped[str_100]
    email: Mapped[str_255]
    hashed_password: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now(timezone.utc)
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=None
    )
    is_admin: Mapped[bool] = mapped_column(default=False)