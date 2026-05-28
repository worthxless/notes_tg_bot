from logging import getLogger

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from database.models.base import Base

logger = getLogger(__name__)

_engine = None
_async_session_factory = None


async def init_db(database_url: str):
    global _engine, _async_session_factory

    logger.info(f"Подключение к базе данных по {database_url}...")

    if _engine is not None:
        logger.warning("База данных уже инициализирована")
        return

    _engine = create_async_engine(
        database_url,
        echo=False,
        pool_size=5,
        max_overflow=10,
    )

    _async_session_factory = async_sessionmaker(
        bind=_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    #await init_tables() не нужно с alembic


# async def init_tables():
#     if _engine is None:
#         raise RuntimeError("Движок БД не инициализирован")
#     async with _engine.begin() as conn:
#         await conn.run_sync(Base.metadata.create_all)


def get_async_session() -> AsyncSession:
    if _async_session_factory is None:
        raise RuntimeError("База данных не инициализирована. Вызовите init_db() сначала.")
    return _async_session_factory()


