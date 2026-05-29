from aiogram import Router
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from database.services.note_service import NoteService
from database.services.user_service import UserService
from schemas.note_schemas import NoteCreateSchema
from schemas.user_schemas import UserCreateSchema


router = Router()


@router.message(CommandStart())
async def start_message(message: Message, **kwargs):
    session: AsyncSession = kwargs['db_session']
    user_service = UserService(session)
    user = await user_service.get_user_by_telegram_id(message.from_user.id)
    if user:
        await message.answer(f"Привет {message.from_user.first_name}!")
        return
    new_user = UserCreateSchema(
        telegram_id=message.from_user.id,
        name=message.from_user.first_name,
        surname=message.from_user.last_name,
        username=message.from_user.username,
    )
    await user_service.create_user(new_user)



@router.message(Command("create_note"))
async def create_note(message: Message, command: CommandObject ,**kwargs):
    session: AsyncSession = kwargs["db_session"]
    user_service = UserService(session)
    note_service = NoteService(session)
    user = await user_service.get_user_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("️ Сначала используйте /start")
        return
    args = command.args
    if not args:
        await message.answer(
            "Неверный формат.\nИспользуй: /create_note {Заметка}")
        return
    note = NoteCreateSchema(user_id=user.id, title=args)
    await note_service.create_note(note)
    await message.answer(f"Создана запись для пользователя {user.id} с title {args}")


@router.message(Command("get_notes"))
async def get_notes(message: Message,**kwargs):
    session: AsyncSession = kwargs["db_session"]
    user_service = UserService(session)
    note_service = NoteService(session)
    user = await user_service.get_user_by_telegram_id(message.from_user.id)
    if user:
        notes: str = await note_service.get_user_notes_formated(user_id=user.id)
        await message.answer(f"ВОТ ТВОИ ЗАМЕТКИ\n {notes}")
