from uuid import UUID

from fastapi import HTTPException

from app.repositories.draft_repository import DraftRepository
from app.repositories.generate_post_repository import GeneratedPostRepository

class DraftService:

    def __init__(
        self,
        *,
        db,
        draft_repository: DraftRepository,
        generated_post_repository: GeneratedPostRepository,
    ):
        self.db = db
        self.drafts = draft_repository
        self.generated_posts = generated_post_repository

    def create_draft(
        self,
        *,
        user_id: UUID,
        generated_post_id: UUID,
    ):

        # Make sure the generated post exists
        generated_post = self.generated_posts.get_by_id(
            generated_post_id=generated_post_id
        )

        if not generated_post:
            raise HTTPException(
                status_code=404,
                detail="Generated post not found",
            )

        # Prevent duplicate saves by the same user
        existing_draft = self.drafts.get_by_generated_post_id(
            generated_post_id=generated_post_id,
            user_id=user_id,
        )

        if existing_draft:
            return existing_draft

        draft = self.drafts.create(
            user_id=user_id,
            generated_post_id=generated_post_id,
        )

        self.db.commit()

        # Make sure created_at / updated_at / id are populated
        self.db.refresh(draft)

        return draft

    def get_drafts(
        self,
        *,
        user_id: UUID,
    ):

        return self.drafts.get_all_by_user_id(
            user_id=user_id
        )

    def get_draft(
        self,
        *,
        draft_id: UUID,
        user_id: UUID,
    ):

        draft = self.drafts.get_by_id(
            draft_id=draft_id,
            user_id=user_id,
        )

        if not draft:
            raise HTTPException(
                status_code=404,
                detail="Draft not found",
            )

        return draft

    def delete_draft(
        self,
        *,
        draft_id: UUID,
        user_id: UUID,
    ):

        draft = self.drafts.get_by_id(
            draft_id=draft_id,
            user_id=user_id,
        )

        if not draft:
            raise HTTPException(
                status_code=404,
                detail="Draft not found",
            )

        self.drafts.delete(
            draft=draft
        )

        self.db.commit()