from uuid import UUID

from sqlalchemy import select

from app.models.enums import MessageRole, MessageType
from app.models.message import Message
from app.repositories.base_repository import BaseRepository


class MessageRepository(BaseRepository):

    def create(
        self,
        *,
        conversation_id: UUID,
        role: MessageRole,
        content: str,
        message_type: MessageType = MessageType.MESSAGE
    ) -> Message:

        message = Message(
            conversation_id=conversation_id,
            role=role,
            type=message_type,
            content=content,
        )

        self.db.add(message)

        return message

    def list_by_conversation(
        self,
        conversation_id: UUID,
    ) -> list[Message]:

        stmt = (
            select(Message)
            .where(
                Message.conversation_id == conversation_id
            )
            .order_by(Message.created_at)
        )

        return list(
            self.db.scalars(stmt)
        )