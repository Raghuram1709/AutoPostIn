from uuid import UUID

from sqlalchemy import select

from app.models.conversation import Conversation
from app.repositories.base_repository import BaseRepository


class ConversationRepository(BaseRepository):

    def create(
        self,
        *,
        user_id: UUID,
        title: str | None = None,
    ) -> Conversation:

        conversation = Conversation(
            user_id=user_id,
            title=title,
        )

        self.db.add(conversation)

        return conversation

    def get(
        self,
        conversation_id: UUID,
    ) -> Conversation | None:

        return self.db.get(
            Conversation,
            conversation_id,
        )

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