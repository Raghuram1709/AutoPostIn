from pydantic import BaseModel


class SchedulePostInput(BaseModel):
    publish_at: expression
    draft_at: expression
    draft_offset_minutes: int | None = None
    timezone: str
    
class expression(BaseModel):
    date_expression: str | None = None
    time_expression: str | None = None
    