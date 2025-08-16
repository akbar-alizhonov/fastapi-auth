from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src import User, AccessRolesRulesSettings
from src.core.service import BaseService
from src.repositories.user import UserRepository
from src.schemas.role import SUserHasPermission


class RoleService(BaseService):
    def __init__(self, session: AsyncSession, repo: UserRepository, user_id: int, current_user: User | None = None):
        super().__init__(session, current_user)
        self.repo = repo
        self.user_id = user_id

    async def get_user_permissions(self):
        user = await self.repo.get(self.user_id)
        query = (
            select(AccessRolesRulesSettings)
            .options(
                selectinload(AccessRolesRulesSettings.role),
                selectinload(AccessRolesRulesSettings.element)
            )
            .where(AccessRolesRulesSettings.role_id == user.role_id)
        )
        result = await self.session.execute(query)

        return result.scalars().all()

    async def has_permission(self, permission_data: SUserHasPermission):
        user = await self.repo.get(self.user_id)
        query = (
            select(AccessRolesRulesSettings)
            .join(AccessRolesRulesSettings.element)
            .where(
                AccessRolesRulesSettings.role_id == user.role_id,
                AccessRolesRulesSettings.element.has(name=permission_data.element)
            )
        )
        result = await self.session.execute(query)
        access_role = result.scalar()

        if not access_role:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Нет такого пользователя с такими правами"
            )

        permission = getattr(access_role, f"{permission_data.action}_permission", False)
        if not permission:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Не достаточно прав"
            )

        return permission