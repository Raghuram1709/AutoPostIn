from uuid import UUID

from app.models.generated_post import GeneratedPost
from app.repositories.base_repository import BaseRepository


class GeneratedPostRepository(BaseRepository):

    def create(
        self,
        *,
        message_id: UUID,
        title: str | None,
        content: str,
    ) -> GeneratedPost:

        generated_post = GeneratedPost(
            message_id=message_id,
            title=title,
            content=content,
        )

        self.db.add(generated_post)

        return generated_post