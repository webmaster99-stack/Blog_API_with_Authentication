"""Initial tables

Revision ID: c308dafe09cf
Revises: 
Create Date: 2025-09-03 12:22:50.695357

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c308dafe09cf'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "users",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True, index=True),
        sa.Column(
            "username",
            sa.String(length=100),
            unique=True,
            index=True,
            nullable=False
        ),

        sa.Column(
            "email",
            sa.String(length=255),
            unique=True,
            index=True,
            nullable=False
        ),

        sa.Column("hashed_password", sa.String, nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.func.now(),
            nullable=False
        ),

        sa.Column(
            "updated_at",
            sa.DateTime(),
            server_default=None,
            nullable=False
        ),

        sa.Column("is_admin", sa.Boolean, default=False)
    )

    op.create_table(
        "posts",
        sa.Column(
            "id",
            sa.Integer,
            primary_key=True,
            autoincrement=True,
            index=True
        ),

        sa.Column(
            "author_id",
            sa.Integer,
            sa.ForeignKey("users.id"),
            nullable=False
        ),

        sa.Column("title", sa.String(length=100), nullable=False),
        sa.Column("content", sa.String, nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.func.now(),
            nullable=False
        ),

        sa.Column(
            "updated_at",
            sa.DateTime(),
            server_default=None,
            nullable=False
        ),
    )

    op.create_table(
        "comments",
        sa.Column(
            "id",
            sa.Integer,
            primary_key=True,
            autoincrement=True,
            index=True
        ),

        sa.Column(
            "author_id",
            sa.Integer,
            sa.ForeignKey("users.id"), nullable=False
        ),

        sa.Column(
            "post_id",
            sa.Integer,
            sa.ForeignKey("post.id"), nullable=False
        ),

        sa.Column("content", sa.String(length=255), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.func.now(),
            nullable=False
        ),

        sa.Column(
            "updated_at",
            sa.DateTime(),
            server_default=None,
            nullable=False
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users")
    op.drop_table("posts")
    op.drop_table("comments")
