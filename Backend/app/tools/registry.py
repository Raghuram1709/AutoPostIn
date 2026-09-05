from app.tools.defintions import TEMPLATE_SCHEMA, GENERATE_POST_SCHEMA
# from app.services.roadmap_service import roadmap_service
from app.services.schedule_service import schedule_service
from app.services.template_picker_service import template_picker
from app.services.generate_post_service import generate_post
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
    "template_picker" : ToolDefinition(
        schema=TEMPLATE_SCHEMA,
        handler=template_picker.get_template_by_category,
        input_model=None
    ),
    "generate_post" : ToolDefinition(
        schema=GENERATE_POST_SCHEMA,
        handler=generate_post.generate_post,
        input_model=None
    )
}

TOOLS_SCHEMA = [
    tool.schema
    for tool in TOOL_REGISTRY.values()
]
