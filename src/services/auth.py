from asyncpg.pgproto.pgproto import timedelta
from fastapi import HTTPException, status, Response, Request
from fastapi.security import OAuth2PasswordRequestForm
from loguru import logger
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from src import User
from src.core.service import BaseService
from src.config.settings import get_settings
from src.exceptions.auth import InvalidCredentials
from src.repositories.user import UserRepository
from src.schemas.token import SToken
from src.schemas.user import SUserCreate, SUserUpdate
from src.utils.security import hash_password, verify_password
from src.utils.token import generate_access_and_refresh_token


class AuthService(BaseService):
    def __init__(
            self,
            session: AsyncSession,
            repo: UserRepository | None = None,
            redis: Redis | None = None,
            current_user: User | None = None
    ):
        super().__init__(session, current_user)
        self.repo = repo
        self.redis = redis

    async def register(self, user_data: SUserCreate) -> User:
        if user_data.password != user_data.repeat_password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Пароли не совпадают",
            )

        user_exist = await self.repo.get_user_by_email(user_data.email)
        if user_exist:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Почта уже занята!"
            )

        hashed_password = hash_password(user_data.password)
        user_data.password = hashed_password

        user = await self.repo.create(user_data)
        await self.session.commit()

        return user

    async def authenticate(self, response: Response, user_data: OAuth2PasswordRequestForm) -> SToken:
        user = await self.repo.get_user_by_email(user_data.username)
        if not user:
            raise InvalidCredentials

        ok = verify_password(user_data.password, user.password)
        if not ok:
            raise InvalidCredentials

        settings = get_settings()
        token = generate_access_and_refresh_token(user.id)
        response.set_cookie("refresh_token", token.refresh_token, httponly=True)
        await self.redis.set(
            token.refresh_token, user.id, ex=timedelta(days=settings.jwt.REFRESH_TOKEN_EXPIRES)
        )
        logger.info(f"USER {user.id} AUTHENTICATED")

        return token

    async def update(self, user_id: int, user_data: SUserUpdate) -> User:
        updated_user = await self.repo.update(user_id, user_data)
        if not updated_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Такой пользователь не найден"
            )

        await self.session.commit()
        return updated_user

    async def delete(self, request: Request, user_id: int) -> None:
        deleted_user = await self.repo.delete(user_id)
        if not deleted_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Такой пользователь не найден"
            )

        await self.redis.delete(request.cookies.get("refresh_token"))
        await self.session.commit()

    async def logout(self, response: Response, request: Request) -> None:
        refresh_token = request.cookies.get("refresh_token")
        if not refresh_token:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Токен не найден"
            )

        response.delete_cookie("refresh_token")
        await self.redis.delete(request.cookies.get("refresh_token"))


