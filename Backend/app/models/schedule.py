import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    Enum,
    ForeignKey,
    Index,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.enums import ScheduleStatus
from app.models.mixins import TimestampMixin, UUIDMixin


class Schedule(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "schedules"

    __table_args__ = (
        Index(
            "ix_schedule_status_draft_at",
            "status",
            "draft_at",
        ),
        Index(
            "ix_schedule_status_publish_at",
            "status",
            "publish_at",
        ),
    )

    section_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("sections.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
        index=True,
    )

    draft_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    publish_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    approval_required: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    status: Mapped[ScheduleStatus] = mapped_column(
        Enum(ScheduleStatus, name="schedule_status"),
        nullable=False,
        default=ScheduleStatus.SCHEDULED,
    )

    section = relationship(
        "Section",
        back_populates="schedule",
    )

    draft = relationship(
        "Draft",
        back_populates="schedule",
        uselist=False,
        cascade="all, delete-orphan",
    )