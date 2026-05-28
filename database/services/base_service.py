from typing import Generic, TypeVar

from sqlalchemy.ext.asyncio import AsyncSession

from database.repositories.base_repository import BaseRepository


TRepo = TypeVar("TRepo", bound=BaseRepository)


class BaseService(Generic[TRepo]):

    repo: TRepo

    def __init__(self, session: AsyncSession):
        self.session = session


