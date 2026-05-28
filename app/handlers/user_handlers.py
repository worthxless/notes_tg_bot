from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from database.services.user_service import UserService
from schemas.user_schema import UserCreateSchema


router = Router()


@router.message(CommandStart())
async def start_message(message: Message, **kwargs):
    session = kwargs['db_session']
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
