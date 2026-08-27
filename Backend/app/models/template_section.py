from uuid import UUID

from sqlalchemy import ForeignKey, Integer, String,Index, UniqueConstraint, Text
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base


class TemplateSection(Base):
    __tablename__ = "template_sections"

    __table_args__ = (
        UniqueConstraint(
            "template_id",
            "section_name",
            name="unique_template_section_name",
        ),
        UniqueConstraint(
            "template_id",
            "section_order",
            name="unique_template_section_order",
        ),
        Index(
            "idx_template_sections_template_id",
            "template_id",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        primary_key=True,
    )

    template_id: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        ForeignKey(
            "templates.id",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    section_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    section_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    instruction: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    template: Mapped["Template"] = relationship(
        "Template",
        back_populates="sections",
    )