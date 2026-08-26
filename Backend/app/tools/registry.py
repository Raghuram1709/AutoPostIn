from app.tools.defintions import ROADMAP_SCHEMA, SCHEDULE_SCHEMA
from app.services.roadmap_service import roadmap_service
from app.services.schedule_service import schedule_service
from app.schemas.schedule import SchedulePostInput
from dataclasses import dataclass
from typing import Any, Callable
from pydantic import BaseModel


@dataclass
class ToolDefinition:
    schema: dict
    handler: Callable
    input_model: type[BaseModel] | None = None


TOOL_REGISTRY = {
    # "analyze_roadmap": ToolDefinition(
    #     schema=ROADMAP_SCHEMA,
    #     handler=roadmap_service.analyze,
    #     input_model=None
    # ),
    # "schedule_post": ToolDefinition(
    #     schema=SCHEDULE_SCHEMA,
    #     handler=schedule_service.schedule_post,
    #     input_model=SchedulePostInput
    # )
}

TOOLS_SCHEMA = [
    tool.schema
    for tool in TOOL_REGISTRY.values()
]