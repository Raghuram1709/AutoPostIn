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
            model=GROQ_MODEL_V1,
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
            user_prompt: str,
            output_format
    ):
        print("strucutred llm called...")
        respone = client_02.beta.chat.completions.parse(
            model=GROQ_MODEL_V2,
             messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.5,
            response_format=output_format
        )
        return respone.choices[0].message.parsed
        


llm = LLM()

