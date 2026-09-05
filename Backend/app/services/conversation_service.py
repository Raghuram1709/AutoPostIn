from uuid import UUID
from sqlalchemy.orm import Session
from app.models.enums import MessageRole, MessageType
from app.schemas.generatePost import GeneratedPost
from app.repositories.conversation_repository import (
    ConversationRepository,
)
from app.repositories.message_repository import (
    MessageRepository,
)
from app.repositories.attachment_repository import (
    AttachmentRepository,
)
from app.repositories.generate_post_repository import GeneratedPostRepository

from app.runtime.conversation import Conversation
from app.runtime.message import Message
from app.runtime.attachment import Attachment
from app.runtime.conversation_manager import (
    conversation_manager,
)
from app.utils.generate_conversation_code import generate_conversation_code


class ConversationService:

    def __init__(
        self,
        db: Session,
    ):
        self.db = db

        self.conversations = ConversationRepository(db)
        self.messages = MessageRepository(db)
        self.attachments = AttachmentRepository(db)
        self.generated_posts = GeneratedPostRepository(db)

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
            code=generate_conversation_code()
        )

        self.db.flush()

        conversation = Conversation(
            id=str(conversation_model.id),
            user_id=str(user_id),
            title=conversation_model.title,
            code=conversation_model.code
        )

        self.db.commit()

        conversation_manager.add(conversation)

        return conversation

    def load(
        self,
        conversation_code: str,
        user_id
    ) -> Conversation:
        runtime = conversation_manager.get(
            conversation_code
        )

        if runtime:
            return runtime

        result = self.conversations.get(
            conversation_code,
            user_id
        )
        if result: print(result)
        if result is None:
            raise ValueError(
                "Conversation not found."
            )
        conversation = result["conversation"]
        messages = result["messages"]
        print(conversation.id, messages)
        runtime = Conversation(
            id=str(conversation.id),
            user_id=str(conversation.user_id),
            code=conversation.code,
            title=conversation.title,
        )

        for message in messages:
            runtime.messages.append(
                Message(
                    role=message.role.value,
                    content=message.content,
                )
            )

        # for attachment in self.attachments.list_by_conversation(
        #     conversation_model.id
        # ):
        #     runtime.attachments.append(
        #         Attachment(
        #             id=str(attachment.id),
        #             filename=attachment.filename,
        #             mime_type=attachment.mime_type,
        #             storage_path=attachment.storage_path,
        #             extracted_text=attachment.extracted_text,
        #         )
        #     )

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
        
        print(">>> ADD USER TURN")
        print(">>> conversation.id:", conversation.id)
        print(">>> conversation.code:", conversation.code)
        print(">>> message:", message)

        conversation.add_user(message)

        message_model = self.messages.create(
            conversation_id=UUID(conversation.id),
            role=MessageRole.USER,
            content=message,
        )

        self.db.flush()

        print(">>> MESSAGE CREATED")
        print(">>> message.id:", message_model.id)
        print(">>> message.conversation_id:", message_model.conversation_id)
        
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


def add_generated_post(
    self,
    *,
    conversation: Conversation,
    post,
) -> GeneratedPost:

    conversation.add_generated_post(post)

    message_model = self.messages.create(
        conversation_id=UUID(conversation.id),
        role=MessageRole.ASSISTANT,
        content=post.content,
        message_type=MessageType.GENERATED_POST,
    )

    self.db.flush()

    generated_post = self.generated_posts.create(
        message_id=message_model.id,
        title=post.title,
        content=post.content,
    )

    self.db.commit()

    return generated_post