from typing import Sequence

from sqlalchemy import select

from database.models.note import Note
from database.repositories.base_repository import BaseRepository


class NoteRepository(BaseRepository[Note]):
    model = Note

    async def get_user_notes(self, user_id: int) -> Sequence[Note]:
        stmt = select(self.model).where(self.model.user_id == user_id)
        result = await self.session.execute(stmt)
        return result.scalars().all()