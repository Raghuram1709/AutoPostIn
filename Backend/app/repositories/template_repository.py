from app.repositories.base_repository import BaseRepository
from sqlalchemy import select
from app.models.template import Template
from sqlalchemy import select
from sqlalchemy.orm import selectinload


class TemplateRepository(BaseRepository):

    def get_templates(self, category: str):
        query = (
            select(Template)
            .options(selectinload(Template.sections))
            .where(Template.category == category)
        )

        result = self.db.execute(query)

        return result.scalars().unique().all()