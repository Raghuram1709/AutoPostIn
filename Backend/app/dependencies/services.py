from fastapi import Depends
from sqlalchemy.orm import Session

from app.dependencies.database import get_db

from app.services.chat_service import ChatService
from app.services.conversation_service import ConversationService
from app.services.document_service import document_service
from app.repositories.draft_repository import DraftRepository
from app.repositories.generate_post_repository import GeneratedPostRepository
from app.services.draft_service import DraftService


def get_conversation_service(
    db: Session = Depends(get_db),
) -> ConversationService:
    return ConversationService(db)


def get_chat_service(
    conversation_service: ConversationService = Depends(
        get_conversation_service
    ),
) -> ChatService:
    return ChatService(
        conversation_service=conversation_service,
        document_service=document_service,
    )

def get_draft_service(
    db: Session = Depends(get_db),
) -> DraftService:

    return DraftService(
        db=db,
        drafts=DraftRepository(db),
        generated_posts=GeneratedPostRepository(db),
    )