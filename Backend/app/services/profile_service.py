from sqlalchemy.orm import Session

from app.repositories.profile import (
    create_profile,
    get_profile_by_id,
)


def get_or_create_profile(
    db: Session,
    user_id: str,
    email: str,
    username: str,
):
    profile = get_profile_by_id(db, user_id)
    print("existing profile:", profile)

    if profile:
        return profile

    return create_profile(
        db=db,
        user_id=user_id,
        email=email,
        username=username,
    )