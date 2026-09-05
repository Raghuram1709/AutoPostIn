from dataclasses import dataclass, field
from typing import Any
from app.schemas.generatePost import GeneratedPost
from app.runtime.message import Message
from app.runtime.attachment import Attachment


@dataclass
class Conversation:
    id: str
    user_id: str
    code: str 
    title: str | None = None
    messages: list[Message] = field(default_factory=list)
    attachments: list[Attachment] = field(default_factory=list)

    # --------------------------------------------------
    # Messages
    # --------------------------------------------------

    def add_user(
        self,
        content: str,
    ) -> None:
        self.messages.append(
            Message(
                role="user",
                content=content,
            )
        )

    def add_assistant(
        self,
        content: str,
    ) -> None:
        self.messages.append(
            Message(
                role="assistant",
                content=content,
            )
        )

    def add_generated_post(
    self,
    post: GeneratedPost,
    ) -> None:

        self.messages.append(
            Message(
                role="assistant",
                content=post.content,
                type="generated_post",
                generated_post={
                    "title": post.title,
                    "content": post.content,
                },
            )
        )
    
    def add_tool_call(
        self,
        *,
        tool_call_id: str,
        tool_name: str,
        arguments: str,
    ) -> None:

        self.messages.append(
            Message(
                role="assistant",
                tool_calls=[
                    {
                        "id": tool_call_id,
                        "type": "function",
                        "function": {
                            "name": tool_name,
                            "arguments": arguments,
                        },
                    }
                ],
            )
        )

    def add_tool_result(
        self,
        *,
        tool_call_id: str,
        result: str,
    ) -> None:

        self.messages.append(
            Message(
                role="tool",
                tool_call_id=tool_call_id,
                content=result,
            )
        )

    # --------------------------------------------------
    # Attachments
    # --------------------------------------------------

    def add_attachment(
        self,
        attachment: Attachment,
    ) -> None:
        self.attachments.append(attachment)

    # --------------------------------------------------
    # Helpers
    # --------------------------------------------------

    def latest_attachment(
        self,
    ) -> Attachment | None:

        if not self.attachments:
            return None

        return self.attachments[-1]

    def get_messages(
        self,
    ) -> list[dict[str, Any]]:

        messages = [
            message.to_openai()
            for message in self.messages
        ]

        if self.attachments:

            attachment_prompt = []

            for attachment in self.attachments:

                attachment_prompt.append(
                    f"""
Filename: {attachment.filename}

MIME Type: {attachment.mime_type}

Content:

{attachment.extracted_text}
"""
                )

            messages.append(
                {
                    "role": "user",
                    "content":
                        "Attached Documents\n\n"
                        + "\n\n------------------------\n\n".join(
                            attachment_prompt
                        ),
                }
            )

        return messages

    def clear(self) -> None:
        self.messages.clear()
        self.attachments.clear()