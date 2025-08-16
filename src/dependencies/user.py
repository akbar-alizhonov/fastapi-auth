from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from src import User
from src.dependencies.session import get_async_session
from src.exceptions.auth import CredentialsException, TokenExpiredException
from src.repositories.user import UserRepository
from src.utils.token import validate_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


async def get_current_user(
        session: Annotated[AsyncSession, Depends(get_async_session)],
        token: Annotated[str, Depends(oauth2_scheme)]
) -> User:
    try:
        repo = UserRepository(session)
        payload = validate_token(token)
        sub = int(payload.get("sub"))

        user = await repo.get(sub)
        if not user:
            raise CredentialsException

        return user

    except (CredentialsException, TokenExpiredException):
        raise

