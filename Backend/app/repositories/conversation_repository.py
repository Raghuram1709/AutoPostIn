from uuid import UUID

from sqlalchemy import select
from fastapi import HTTPException
from app.models.conversation import Conversation
from app.models.message import Message
from app.repositories.base_repository import BaseRepository


class ConversationRepository(BaseRepository):

    def create(
        self,
        *,
        user_id: UUID,
        title: str | None = None,
        code
    ) -> Conversation:

        conversation = Conversation(
            user_id=user_id,
            title=title,
            code=code
        )

        self.db.add(conversation)

        return conversation

    def get(
        self,
        conversation_code,
        user_id
    ) -> Conversation | None:

        conversation = (
                self.db.query(Conversation)
                .filter(Conversation.code == conversation_code,
                        Conversation.user_id == user_id)
                .first()
            )

        if not conversation:
            raise HTTPException(
                    status_code=404,
                    detail="Conversation not found"
            )

        messages = (
                self.db.query(Message)
                .filter(Message.conversation_id == conversation.id)
                .order_by(Message.created_at)
                .all()
        )
        
        return {
            "conversation": conversation,
            "messages": messages
        }

    def list_by_user(
        self,
        user_id: UUID,
    ) -> list[Conversation]:

        stmt = (
            select(Conversation)
            .where(
                Conversation.user_id == user_id
            )
            .order_by(
                Conversation.last_message_at.desc()
            )
        )

        return list(
            self.db.scalars(stmt)
        )

    def delete(
        self,
        conversation: Conversation,
    ) -> None:

        self.db.delete(conversation)