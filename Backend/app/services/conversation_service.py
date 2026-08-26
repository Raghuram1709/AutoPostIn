from uuid import UUID
from sqlalchemy.orm import Session
from app.models.enums import MessageRole
from app.repositories.conversation_repository import (
    ConversationRepository,
)
from app.repositories.message_repository import (
    MessageRepository,
)
from app.repositories.attachment_repository import (
    AttachmentRepository,
)
from app.runtime.conversation import Conversation
from app.runtime.message import Message
from app.runtime.attachment import Attachment
from app.runtime.conversation_manager import (
    conversation_manager,
)



class ConversationService:

    def __init__(
        self,
        db: Session,
    ):
        self.db = db

        self.conversations = ConversationRepository(db)
        self.messages = MessageRepository(db)
        self.attachments = AttachmentRepository(db)

    # ---------------------------------------------------------
    # Conversation
    # ---------------------------------------------------------

    def create(
        self,
        *,
        user_id: UUID,
        title: str | None = None,
    ) -> Conversation:

        conversation_model = self.conversations.create(
            user_id=user_id,
            title=title,
        )

        self.db.flush()

        conversation = Conversation(
            id=str(conversation_model.id),
            user_id=str(user_id),
            title=conversation_model.title,
        )

        self.db.commit()

        conversation_manager.add(conversation)

        return conversation

    def load(
        self,
        conversation_id: str,
    ) -> Conversation:
        conversation_id = UUID(conversation_id)
        runtime = conversation_manager.get(
            str(conversation_id)
        )

        if runtime:
            return runtime

        conversation_model = self.conversations.get(
            conversation_id
        )

        if conversation_model is None:
            raise ValueError(
                "Conversation not found."
            )

        runtime = Conversation(
            id=str(conversation_model.id),
            user_id=str(conversation_model.user_id),
            title=conversation_model.title,
        )

        for message in self.messages.list_by_conversation(
            conversation_model.id
        ):
            runtime.messages.append(
                Message(
                    role=message.role.value,
                    content=message.content,
                )
            )

        for attachment in self.attachments.list_by_conversation(
            conversation_model.id
        ):
            runtime.attachments.append(
                Attachment(
                    id=str(attachment.id),
                    filename=attachment.filename,
                    mime_type=attachment.mime_type,
                    storage_path=attachment.storage_path,
                    extracted_text=attachment.extracted_text,
                )
            )

        conversation_manager.add(runtime)

        return runtime

    # ---------------------------------------------------------
    # User Turn
    # ---------------------------------------------------------

    def add_user_turn(
        self,
        *,
        conversation: Conversation,
        message: str,
        attachments: list[Attachment]
    ) -> None:
        print(">>> add_user_turn called")

        conversation.add_user(message)

        message_model = self.messages.create(
            conversation_id=UUID(conversation.id),
            role=MessageRole.USER,
            content=message,
        )

        self.db.flush()

        for attachment in attachments:

            conversation.add_attachment(attachment)

            self.attachments.create(
                conversation_id=UUID(conversation.id),
                message_id=message_model.id,
                filename=attachment.filename,
                mime_type=attachment.mime_type,
                storage_path=attachment.storage_path,
                extracted_text=attachment.extracted_text,
            )

        self.db.commit()
        print(">>> Messages:", conversation.messages)
        print(">>> Attachments:", conversation.attachments)

    # ---------------------------------------------------------
    # Assistant Turn
    # ---------------------------------------------------------

    def add_assistant_turn(
        self,
        *,
        conversation: Conversation,
        content: str,
    ) -> None:

        conversation.add_assistant(content)

        self.messages.create(
            conversation_id=UUID(conversation.id),
            role=MessageRole.ASSISTANT,
            content=content,
        )

        self.db.commit()

    # ---------------------------------------------------------
# Tool Call
# ---------------------------------------------------------

    def add_tool_call(
        self,
        *,
        conversation: Conversation,
        tool_call_id: str,
        tool_name: str,
        arguments: str,
    ) -> None:

        conversation.add_tool_call(
            tool_call_id=tool_call_id,
            tool_name=tool_name,
            arguments=arguments,
        )


    # ---------------------------------------------------------
    # Tool Result
    # ---------------------------------------------------------

    def add_tool_result(
        self,
        *,
        conversation: Conversation,
        tool_call_id: str,
        result: str,
    ) -> None:

        conversation.add_tool_result(
            tool_call_id=tool_call_id,
            result=result,
        )

    # ---------------------------------------------------------
    # List
    # ---------------------------------------------------------

    def list(
        self,
        user_id: UUID,
    ):

        return self.conversations.list_by_user(
            user_id
        )

    # ---------------------------------------------------------
    # Delete
    # ---------------------------------------------------------

    def delete(
        self,
        conversation_id: str,
    ):
        conversation_id = UUID(conversation_id)
        conversation = self.conversations.get(
            conversation_id
        )

        if conversation is None:
            return

        self.conversations.delete(
            conversation
        )

        self.db.commit()

        conversation_manager.remove(
            str(conversation_id)
        )

