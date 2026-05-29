from sqlalchemy.ext.asyncio import AsyncSession

from database.models.user import User
from database.repositories.user_repository import UserRepository
from database.services.base_service import BaseService
from schemas.user_schemas import UserCreateSchema


class UserService(BaseService[UserRepository]):

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)
        self.repo = UserRepository(session)

    async def get_user_by_telegram_id(self, telegram_id: int) -> User | None:
        return await self.repo.get_by_telegram_id(telegram_id)


    async def create_user(self, user_data: UserCreateSchema) -> User:
        return await self.repo.create(user_data.model_dump(exclude_none=True))
