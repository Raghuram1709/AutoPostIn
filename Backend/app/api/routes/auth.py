from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.auth import get_current_user
from app.dependencies.database import get_db
from app.services.profile_service import get_or_create_profile
from app.schemas.auth import ProfileResponse, CurrentUser

router = APIRouter()


@router.get("/me", response_model=ProfileResponse)
async def me(
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = get_or_create_profile(
        db=db,
        user_id=current_user.id,
        email=current_user.email,
        username=current_user.username,
    )

    return profile