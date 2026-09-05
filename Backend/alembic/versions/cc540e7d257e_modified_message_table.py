"""modified message table

Revision ID: cc540e7d257e
Revises: 8ef195156066
Create Date: 2026-09-01 18:16:00.617944

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision = "cc540e7d257e"
down_revision = "8ef195156066"
branch_labels = None
depends_on = None
def upgrade() -> None:

    message_type_enum = postgresql.ENUM(
        "message",
        "generated_post",
        name="message_type",
    )

    message_type_enum.create(
        op.get_bind(),
        checkfirst=True,
    )

    op.add_column(
        "messages",
        sa.Column(
            "type",
            message_type_enum,
            nullable=True,
        ),
    )

    op.execute(
        """
        UPDATE messages
        SET type = 'message'
        WHERE type IS NULL
        """
    )

    op.alter_column(
        "messages",
        "type",
        nullable=False,
    )
def downgrade() -> None:

    op.drop_column(
        "messages",
        "type",
    )

    message_type_enum = postgresql.ENUM(
        "message",
        "generated_post",
        name="message_type",
    )

    message_type_enum.drop(
        op.get_bind(),
        checkfirst=True,
    )