from app.schemas.generatePost import GeneratedPost as GeneratedPostSchema
from app.ai.prompts import GENERATE_POST_PROMPT
from app.ai.llm import llm


class GeneratePost:

    def generate_post(self, *, context, prompt):

        print("generate_post is called, and about to make a call to llm")

        post = llm.structured_llm(
            system_prompt=GENERATE_POST_PROMPT,
            user_prompt=prompt,
            output_format=GeneratedPostSchema,
        )

        generated_post = context.conversation_service.add_generated_post(
            conversation=context.conversation,
            post=post,
        )

        return generated_post


generate_post = GeneratePost()