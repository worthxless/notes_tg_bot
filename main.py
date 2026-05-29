import asyncio

from app.bot.instances import run_bot
from config.settings import settings
from database.initalization import init_db
from logger import get_logger

from database.models import User, Note


logger = get_logger(__name__)

async def main():
    await init_db(settings.DATABASE_URL_STR)

    logger.info("Запуск бота...")

    await run_bot()



if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен через Ctrl+C")