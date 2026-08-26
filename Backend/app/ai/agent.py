import json

from app.ai.llm import general_llm
from app.runtime.conversation import Conversation
from app.tools.tool_manager import ToolManager
from app.tools.registry import TOOLS_SCHEMA

class Agent:

    async def run(
        self,
        *,
        context
    ):
        tool_manager = ToolManager(context=context)
        count = 0
        while True:
            count += 1
            print("count value:",{count})
            print(json.dumps(context.conversation.get_messages(), indent=2))
            response = general_llm.generate(
                messages=context.conversation.get_messages(),
                tools=TOOLS_SCHEMA
            )
            if(response):
                print("got the response waiting to steaming")

            assistant_text = ""

            tool_calls = {}

            for chunk in response:

                if not chunk.choices:
                    continue

                delta = chunk.choices[0].delta

                # --------------------------
                # Stream assistant response
                # --------------------------
                if delta.content:

                    assistant_text += delta.content

                    yield delta.content

                # --------------------------
                # Collect tool calls
                # --------------------------

                if delta.tool_calls:

                    for tc in delta.tool_calls:

                        index = tc.index

                        if index not in tool_calls:

                            tool_calls[index] = {
                                "id": "",
                                "name": "",
                                "arguments": "",
                            }

                        if tc.id:
                            tool_calls[index]["id"] = tc.id

                        if tc.function:

                            if tc.function.name:
                                tool_calls[index]["name"] = (
                                    tc.function.name
                                )

                            if tc.function.arguments:
                                tool_calls[index]["arguments"] += (
                                    tc.function.arguments
                                )

            # ------------------------------------
            # No tool call
            # ------------------------------------

            if not tool_calls:

                context.conversation_service.add_assistant_turn(
                    conversation=context.conversation,
                    content=assistant_text,
                )

                return

            # ------------------------------------
            # Execute tools
            # ------------------------------------
            print(tool_calls.values())
            for tool in tool_calls.values():
                
                print(tool)
                print("calling the tool")
                await tool_manager.execute(tool_call=tool,)

agent = Agent()