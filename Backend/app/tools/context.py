from dataclasses import dataclass

from app.runtime.conversation import Conversation
from app.schemas.roadmap import RoadmapOutput
from uuid import UUID
from sqlalchemy.orm import Session

@dataclass
class ToolContext:
    db: Session
    user_id: UUID

    conversation: Conversation
    conversation_service: object

    analyzed_roadmap: RoadmapOutput | None = None
    roadmap_id: UUID | None = None