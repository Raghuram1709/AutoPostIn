from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class DraftCreate(BaseModel):
    generated_post_id: UUID


class DraftResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    generated_post_id: UUID
    title: str | None
    content: str
    created_at: datetime
    updated_at: datetime