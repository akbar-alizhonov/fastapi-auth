from sqlalchemy.ext.asyncio import AsyncSession

from src import User


class Base:

    def __init__(self, session: AsyncSession, current_user: User | None = None):
        self.session = session
        self.current_user = current_user
