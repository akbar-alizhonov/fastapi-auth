from abc import ABC, abstractmethod
from typing import Optional

from src.core.base import Base


class BaseRepository(Base, ABC):
    model = None

    @abstractmethod
    async def create(self, *args, **kwargs):
        ...

    @abstractmethod
    async def update(self, *args, **kwargs):
        ...

    @abstractmethod
    async def delete(self, *args, **kwargs):
        ...

    async def get(self, pk: int) -> Optional[model]:
        row = await self.session.get(self.model, pk)
        return row
