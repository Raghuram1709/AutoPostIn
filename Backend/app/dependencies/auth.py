from fastapi import Header, HTTPException

from app.core.security import verify_token
from app.schemas.auth import CurrentUser


def get_current_user(
    authorization: str = Header(...)
) -> CurrentUser:

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Invalid authorization header",
        )

    token = authorization.removeprefix("Bearer ")

    payload = verify_token(token)

    return CurrentUser(
        id=payload["sub"],
        email=payload.get("email"),
        username=payload["user_metadata"]["username"],
        role=payload.get("role"),
    )