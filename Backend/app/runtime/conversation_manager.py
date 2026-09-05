from app.runtime.conversation import Conversation


class ConversationManager:

    def __init__(self):
        self._conversations: dict[str, Conversation] = {}

    # ---------------------------------------------------------
    # Runtime Cache
    # ---------------------------------------------------------

    def add(
        self,
        conversation: Conversation,
    ) -> None:
        self._conversations[conversation.id] = conversation

    def get(
        self,
        conversation_code: str,
    ) -> Conversation | None:
        return self._conversations.get(conversation_code)

    def exists(
        self,
        conversation_id: str,
    ) -> bool:
        return conversation_id in self._conversations

    def remove(
        self,
        conversation_id: str,
    ) -> None:
        self._conversations.pop(
            conversation_id,
            None,
        )

    def clear(self) -> None:
        self._conversations.clear()


conversation_manager = ConversationManager()