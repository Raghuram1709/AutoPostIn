from functools import lru_cache
from fastapi import HTTPException
import jwt
from jwt import PyJWKClient
from app.core.config import settings


@lru_cache
def get_jwk_client():
    return PyJWKClient(settings.SUPABASE_JWKS_URL)


def verify_token(token: str):
    try:
        signing_key = get_jwk_client().get_signing_key_from_jwt(token)

        payload = jwt.decode(
            token,
            signing_key.key,
            algorithms=["ES256"],
            audience="authenticated",
        )

        return payload

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )