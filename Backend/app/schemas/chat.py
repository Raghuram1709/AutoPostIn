from pydantic import BaseModel

class ChatResponse(BaseModel):
    reply: str
    success: bool


class TopicOutput(BaseModel):
    order_index: int
    title: str
    description: str


class SectionOutput(BaseModel):
    order_index: int
    title: str
    description: str
    topics: list[TopicOutput]


class RoadmapOutput(BaseModel):
    title: str
    description: str
    sections: list[SectionOutput]