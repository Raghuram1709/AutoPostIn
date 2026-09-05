from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models.draft import Draft
from app.repositories.base_repository import BaseRepository


class DraftRepository(BaseRepository):

    def create(
        self,
        *,
        user_id: UUID,
        generated_post_id: UUID,
    ) -> Draft:

        draft = Draft(
            user_id=user_id,
            generated_post_id=generated_post_id,
        )

        self.db.add(draft)

        return draft

    def get_by_id(
        self,
        *,
        draft_id: UUID,
        user_id: UUID,
    ) -> Draft | None:

        statement = (
            select(Draft)
            .options(
                joinedload(Draft.generated_post)
            )
            .where(
                Draft.id == draft_id,
                Draft.user_id == user_id,
            )
        )

        return self.db.scalar(statement)

    def get_by_generated_post_id(
        self,
        *,
        generated_post_id: UUID,
        user_id: UUID,
    ) -> Draft | None:

        statement = (
            select(Draft)
            .where(
                Draft.generated_post_id == generated_post_id,
                Draft.user_id == user_id,
            )
        )

        return self.db.scalar(statement)

    def get_all_by_user_id(
        self,
        *,
        user_id: UUID,
    ) -> list[Draft]:

        statement = (
            select(Draft)
            .options(
                joinedload(Draft.generated_post)
            )
            .where(
                Draft.user_id == user_id
            )
            .order_by(
                Draft.created_at.desc()
            )
        )

        return list(
            self.db.scalars(statement).all()
        )

    def delete(
        self,
        *,
        draft: Draft,
    ) -> None:

        self.db.delete(draft)