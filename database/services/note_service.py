from typing import Sequence
from sqlalchemy.ext.asyncio import AsyncSession

from database.models.note import Note
from database.repositories.note_repository import NoteRepository
from database.services.base_service import BaseService
from schemas.note_schemas import NoteCreateSchema


class NoteService(BaseService[NoteRepository]):

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)
        self.repo = NoteRepository(session)

    async def create_note(self, note: NoteCreateSchema) -> Note:
        return await self.repo.create(note.model_dump(exclude_none=True))

    async def get_user_notes_formated(self, user_id: int) -> str:
        notes = await self.repo.get_user_notes(user_id)
        lines: list[str] = []
        if notes:
            for i, note in enumerate(notes, 1):
                title = note.title or "Без названия"
                lines.append(f"{i}. {title}")
        return "\n\n".join(lines)


