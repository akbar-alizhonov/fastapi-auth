from datetime import timedelta, datetime, timezone

import jwt

from src.config.settings import get_settings
from src.exceptions.auth import CredentialsException, TokenExpiredException
from src.schemas.token import SToken


def generate_token(to_encode: dict, expires_delta: timedelta) -> str:
    settings = get_settings()
    expire = datetime.now(timezone.utc) + expires_delta

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.jwt.SECRET_KEY, settings.jwt.ALGORITHM)

    return encoded_jwt


def generate_access_and_refresh_token(user_id: int) -> SToken:
    settings = get_settings()
    to_encode = {"sub": str(user_id)}

    access_token = generate_token(to_encode, timedelta(minutes=settings.jwt.ACCESS_TOKEN_EXPIRES))
    refresh_token = generate_token(to_encode, timedelta(days=settings.jwt.REFRESH_TOKEN_EXPIRES))

    return SToken(access_token=access_token, refresh_token=refresh_token, token_type="bearer")


def validate_token(token: str) -> dict:
    settings = get_settings()

    try:
        payload = jwt.decode(token, settings.jwt.SECRET_KEY, algorithms=[settings.jwt.ALGORITHM])

        user_id = payload.get("sub")
        if not user_id:
            raise CredentialsException

        exp = payload.get("exp")
        if (not exp) or (int(exp) < datetime.now(timezone.utc).timestamp()):
            raise TokenExpiredException

        return payload

    except jwt.InvalidTokenError:
        raise