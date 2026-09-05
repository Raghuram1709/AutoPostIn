from uuid import UUID

from fastapi import APIRouter, Depends

from app.dependencies.auth import get_current_user
from app.dependencies.services import get_draft_service
from app.schemas.auth import CurrentUser
from app.schemas.draft import DraftCreate
from app.services.draft_service import DraftService


router = APIRouter()


@router.post("/")
def create_draft(
    payload: DraftCreate,
    current_user: CurrentUser = Depends(get_current_user),
    draft_service: DraftService = Depends(get_draft_service),
):
    return draft_service.create(
        user_id=current_user.id,
        generated_post_id=payload.generated_post_id,
    )


@router.get("/")
def list_drafts(
    current_user: CurrentUser = Depends(get_current_user),
    draft_service: DraftService = Depends(get_draft_service),
):
    return draft_service.list(
        user_id=current_user.id,
    )


@router.get("/{draft_id}")
def get_draft(
    draft_id: UUID,
    current_user: CurrentUser = Depends(get_current_user),
    draft_service: DraftService = Depends(get_draft_service),
):
    return draft_service.get(
        draft_id=draft_id,
        user_id=current_user.id,
    )


@router.delete("/{draft_id}")
def delete_draft(
    draft_id: UUID,
    current_user: CurrentUser = Depends(get_current_user),
    draft_service: DraftService = Depends(get_draft_service),
):
    draft_service.delete(
        draft_id=draft_id,
        user_id=current_user.id,
    )

    return {
        "message": "Draft deleted successfully."
    }