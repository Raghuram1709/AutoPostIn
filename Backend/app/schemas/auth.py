from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr

class CurrentUser(BaseModel):
    id: str
    email: EmailStr | None = None
    username: str
    role: str | None = None

class ProfileResponse(BaseModel):
    id: UUID
    username: str
    email: str
    avatar_url: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)