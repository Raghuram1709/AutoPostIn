import uuid

from sqlalchemy import (
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.mixins import TimestampMixin, UUIDMixin


class Section(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "sections"

    __table_args__ = (
        UniqueConstraint(
            "roadmap_id",
            "order_index",
            name="uq_section_order",
        ),
    )

    roadmap_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("roadmaps.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    order_index: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    roadmap = relationship(
        "Roadmap",
        back_populates="sections",
    )

    topics = relationship(
        "Topic",
        back_populates="section",
        cascade="all, delete-orphan",
        order_by="Topic.order_index",
    )

    schedule = relationship(
        "Schedule",
        back_populates="section",
        uselist=False,
        cascade="all, delete-orphan",
    )