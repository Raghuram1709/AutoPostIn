import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.mixins import TimestampMixin, UUIDMixin


class LinkedInAccount(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "linkedin_accounts"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("profiles.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
        index=True,
    )

    linkedin_user_id: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
    )

    access_token: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    profile_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    profile = relationship(
        "Profile",
        back_populates="linkedin_account",
    )