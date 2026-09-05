from pydantic import BaseModel, Field


class GeneratedPost(BaseModel):

    title: str = Field(
        description=(
            "A small and concise title that suits the generated content."
        )
    )

    content: str = Field(
        description=(
            "The complete, publish-ready social media post. "
            "Include the entire post exactly as it should appear when displayed "
            "to the user, including all sections, formatting, emojis, calls to action, "
            "links, and hashtags when required or appropriate. "
            "Hashtags must be included directly in this field and must not be returned separately."
        )
    )