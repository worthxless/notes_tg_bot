from typing import Callable, Dict, Any, Awaitable

from aiogram import BaseMiddleware
from aiogram.types import Update
from sqlalchemy.ext.asyncio import AsyncSession

from database.initalization import get_async_session


class DatabaseSessionMiddleware(BaseMiddleware):

    async def __call__(
        self,
        handler: Callable[[Update, Dict[str, Any]], Awaitable[None]],
        event: Update,
        data: Dict[str, Any],
    ) -> Any:

        session: AsyncSession = get_async_session()

        data["db_session"] = session

        try:
            result = await handler(event, data)
            await session.commit()
            return result
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

