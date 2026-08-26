import inspect
import json

from pydantic import BaseModel, ValidationError

from app.tools.registry import TOOL_REGISTRY
from app.tools.context import ToolContext


class ToolManager:

    def __init__(
        self,
        *,
        context
    ):
        self.context = context

    async def execute(
        self,
        *,
        tool_call,
    ):
        print("Entering tool execute...")

        tool_name = tool_call["name"]

        tool = TOOL_REGISTRY.get(tool_name)

        if tool is None:
            raise ValueError(
                f"Unknown tool: {tool_name}"
            )

        handler = tool.handler

        # 1. Parse raw arguments from LLM
        # --------------------------------------------------

        try:
            arguments = json.loads(
                tool_call["arguments"]
            )
        except json.JSONDecodeError as e:
            raise ValueError(
                f"Invalid JSON arguments for "
                f"'{tool_name}': {e}"
            ) from e

        # 2. Validate arguments if the tool requires it
        # --------------------------------------------------
        if tool.input_model is not None:

            try:
                validated = tool.input_model.model_validate(
                    arguments
                )

            except ValidationError as e:
                raise ValueError(
                    f"Invalid arguments for "
                    f"'{tool_name}': {e}"
                ) from e

        else:
            validated = None

        # 3. Store the tool call
        # -------------------------------------------------
        self.context.conversation_service.add_tool_call(
            conversation=self.context.conversation,
            tool_call_id=tool_call["id"],
            tool_name=tool_name,
            arguments=arguments,
        )

        # 4. Execute handler
        # --------------------------------------------------

        print("Executing tool...")
        try:

            if validated is None:
                result = handler(
                    context=self.context
                )

            else:
                result = handler(
                    context=self.context,
                    **validated.model_dump()
                )

            if inspect.isawaitable(result):
                result = await result

        except Exception:
            raise

        # 5. Serialize result
        # --------------------------------------------------
        if isinstance(result, BaseModel):
            tool_result = result.model_dump_json()

        elif isinstance(result, dict):
            tool_result = json.dumps(result)

        else:
            tool_result = str(result)

     
        # 6. Store tool result
        # -------------------------------
        self.context.conversation_service.add_tool_result(
            conversation=self.context.conversation,
            tool_call_id=tool_call["id"],
            result=tool_result,
        )

        return result