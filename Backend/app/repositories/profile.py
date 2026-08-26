from sqlalchemy.orm import Session
from app.models.profile import Profile


def get_profile_by_id(db: Session, user_id: str):
    
    return (
        db.query(Profile)
        .filter(Profile.id == user_id)
        .first()
    )


def create_profile(
    db: Session,
    user_id: str,
    email: str,
    username: str,
):
    print("creating profile...")
    profile = Profile(
        id=user_id,
        email=email,
        username=username,
    )

    db.add(profile)
    db.commit()
    db.refresh(profile)

    print("profile created!")
    return profile