from app.utils.date_parser import normalize_date, parse_user_datetime

class ScheduleService:
    def schedule_post(self, *, context,publish_at, draft_at, draft_offset_minutes, timezone):
        roadmap = context.analyzedroadmap
        if publish_at:
            schedule_at = parse_user_datetime(publish_at)
        


    

schedule_service = ScheduleService()