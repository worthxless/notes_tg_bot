from aiogram import Bot, Dispatcher

from app.handlers import main_handlers
from app.middlewares.database_session import DatabaseSessionMiddleware
from config.settings import settings



bot = Bot(token=settings.BOT_TOKEN)

dp = Dispatcher()
dp.include_routers(main_handlers.router)
dp.update.middleware(DatabaseSessionMiddleware())


async def run_bot():
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


