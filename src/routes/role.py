from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src import User
from src.dependencies.session import get_async_session
from src.dependencies.user import get_current_user
from src.repositories.user import UserRepository
from src.schemas.role import SAccessRolesRulesSettingsBase, SUserHasPermission
from src.services.role import RoleService

router = APIRouter(tags=["Role & Permission"], prefix="/roles")


@router.get("/user/{user_id}/permissions", response_model=list[SAccessRolesRulesSettingsBase])
async def get_user_permissions(
        user_id: int,
        session: Annotated[AsyncSession, Depends(get_async_session)],
        user: Annotated[User, Depends(get_current_user)]
):
    repo = UserRepository(session)
    serv = RoleService(session, repo=repo, user_id=user_id)

    return await serv.get_user_permissions()


@router.get("/user/{user_id}/has_permission", response_model=bool)
async def has_permission(
        user_id: int,
        permission_data: Annotated[SUserHasPermission, Depends()],
        session: Annotated[AsyncSession, Depends(get_async_session)],
        user: Annotated[User, Depends(get_current_user)]
):
    repo = UserRepository(session)
    serv = RoleService(session, repo=repo, user_id=user_id)

    return await serv.has_permission(permission_data)