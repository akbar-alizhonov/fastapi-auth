from typing import Annotated

from fastapi import APIRouter, Depends, Response, status, Request
from fastapi.security import OAuth2PasswordRequestForm
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from src import User
from src.dependencies.redis import get_redis_pool
from src.dependencies.session import get_async_session
from src.dependencies.user import get_current_user
from src.repositories.user import UserRepository
from src.schemas.token import SToken
from src.schemas.user import SUserCreate, SUserUpdate, SUserGet
from src.services.auth import AuthService

router = APIRouter(tags=["Auth"], prefix="/auth")


@router.post("/login", response_model=SToken, status_code=status.HTTP_200_OK)
async def login(
        response: Response,
        user_data: Annotated[OAuth2PasswordRequestForm, Depends()],
        session: Annotated[AsyncSession, Depends(get_async_session)],
        redis: Annotated[Redis, Depends(get_redis_pool)],
):
    repo = UserRepository(session=session)
    serv = AuthService(session, repo=repo, redis=redis)
    token = await serv.authenticate(response, user_data)

    return token


@router.post("/register", response_model=SUserGet, status_code=status.HTTP_201_CREATED)
async def register(
        user_data: Annotated[SUserCreate, Depends()],
        session: Annotated[AsyncSession, Depends(get_async_session)]
):
    repo = UserRepository(session)
    serv = AuthService(session, repo=repo)
    user = await serv.register(user_data)

    return user


@router.put("/user/{user_id}/update", response_model=SUserGet, status_code=status.HTTP_200_OK)
async def update(
        user_id: int,
        user_update: Annotated[SUserUpdate, Depends()],
        session: Annotated[AsyncSession, Depends(get_async_session)],
        user: Annotated[User, Depends(get_current_user)],
):
    repo = UserRepository(session)
    serv = AuthService(session, repo=repo)
    updated_user = await serv.update(user_id, user_update)

    return updated_user


@router.delete("/user/{user_id}/delete", status_code=status.HTTP_204_NO_CONTENT)
async def delete(
        user_id: int,
        request: Request,
        session: Annotated[AsyncSession, Depends(get_async_session)],
        redis: Annotated[Redis, Depends(get_redis_pool)],
        user: Annotated[User, Depends(get_current_user)],
):
    repo = UserRepository(session)
    serv = AuthService(session, repo=repo, redis=redis)
    await serv.delete(request, user_id)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
        response: Response,
        request: Request,
        session: Annotated[AsyncSession, Depends(get_async_session)],
        redis: Annotated[Redis, Depends(get_redis_pool)],
        user: Annotated[User, Depends(get_current_user)],
):
    serv = AuthService(session, redis=redis)
    await serv.logout(response, request)

