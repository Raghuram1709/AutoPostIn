from dataclasses import dataclass
from typing import Any


@dataclass
class Message:
    role: str
    content: str | None = None
    type: str = "message"

    generated_post: dict[str, Any] | None = None

    tool_calls: list[dict[str, Any]] | None = None
    tool_call_id: str | None = None


    def to_openai(self) -> dict[str, Any]:
        message = {
            "role": self.role,
        }

        if self.content is not None:
            message["content"] = self.content

        if self.tool_calls is not None:
            message["tool_calls"] = self.tool_calls

        if self.tool_call_id is not None:
            message["tool_call_id"] = self.tool_call_id

        return message