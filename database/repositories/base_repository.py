from typing import Generic, Any, Optional, Sequence, TypeVar

from sqlalchemy import update, delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from database.models.base import Base as BaseModel

ModelType = TypeVar('ModelType', bound=BaseModel)


class BaseRepository(Generic[ModelType]):

    model: type[ModelType]

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, id: Any) -> Optional[ModelType]:
        stmt = select(self.model).where(self.model.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(
            self, limit: int = 100, offset: int = 0
    ) -> Sequence[ModelType]:
        stmt = select(self.model).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def create(self, obj_in: dict) -> ModelType:
        """Создаёт объект и добавляет в сессию. """
        obj = self.model(**obj_in)
        self.session.add(obj)
        await self.session.flush()
        await self.session.refresh(obj)
        return obj

    async def update(self, id: Any, obj_in: dict) -> Optional[ModelType]:
        if not obj_in:
            return await self.get_by_id(id)

        stmt = (
            update(self.model)
            .where(self.model.id == id)
            .values(**obj_in)
            .returning(self.model)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def delete(self, id: Any) -> Optional[ModelType]:
        stmt = (
            delete(self.model)
            .where(self.model.id == id)
            .returning(self.model)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def exists(self, **kwargs) -> bool:
        """Эффективная проверка существования без загрузки всей строки"""
        stmt = select(func.count()).select_from(self.model).filter_by(**kwargs)
        count = await self.session.scalar(stmt)
        return count > 0