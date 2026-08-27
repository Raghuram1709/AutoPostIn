from app.core.config import client_01, client_02, NVIDIA_MODEL, GROQ_MODEL_V1, GROQ_MODEL_V2, GENERAL_MODEL
from app.services.document_service import ParsedDocument
from app.schemas.roadmap import RoadmapOutput
from app.ai.prompts import GENERAL_SYSTEM_PROMPT

class LLM:
    """Thin wrapper around the OpenAI Responses API."""

    def generate(
        self,
        *,
        messages: list,
        tools
    ):
        print("LLm called...")
        return client_02.chat.completions.create(
            model=GROQ_MODEL_V2,
            messages= [
                {
                    "role": "system",
                    "content": GENERAL_SYSTEM_PROMPT
                },
                *messages
            ],
            tools=tools,
            stream=True
        )


    def structured_llm(
            self,
            *,
            system_prompt: str,
            user_prompt: str
    ):
        print("strucutred llm called...")
        return client_01.responses.parse(
            model=NVIDIA_MODEL,
            instructions= system_prompt,
            input= user_prompt,
            temperature=0.5,
            text_format=RoadmapOutput
        )
        


general_llm = LLM()

