from loguru import logger
from sqlalchemy import select

from src import User
from src.core.repository import BaseRepository
from src.schemas.user import SUserCreate, SUserUpdate


class UserRepository(BaseRepository):
    model = User

    async def create(self, user_data: SUserCreate) -> User:
        user = User(**user_data.model_dump(exclude={"repeat_password"}))
        self.session.add(user)
        await self.session.flush()
        logger.info(f"CREATED NEW USER: {user.id}")

        return user

    async def delete(self, user_id: int) -> None:
        user = await self.get(user_id)
        if not user or not user.is_active:
            return

        user.is_active = False
        logger.info(f"DELETED USER: {user.id}")

        return user

    async def update(self, user_id: int, user_data: SUserUpdate) -> User | None:
        user = await self.get(user_id)
        if not user or not user.is_active:
            return

        for key, value in user_data.model_dump().items():
            if value is not None:
                setattr(user, key, value)

        await self.session.flush()
        logger.info(f"UPDATED USER: {user.id}")

        return user

    async def get_user_by_email(self, email: str) -> User | None:
        query = (
            select(User)
            .where(
                User.email == email,
                User.is_active.is_(True)
            )
        )
        result = await self.session.execute(query)

        return result.scalar()