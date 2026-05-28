from sqlalchemy import select

from database.models.user import User
from database.repositories.base_repository import BaseRepository


class UserRepository(BaseRepository[User]):
    model=User

    async def get_by_telegram_id(self, telegram_id: int) -> User | None:
        stmt = select(self.model).where(self.model.telegram_id == telegram_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()