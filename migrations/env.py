# migrations/env.py
import asyncio
from logging.config import fileConfig
import alembic_postgresql_enum

from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

# 🔥 ИМПОРТИРУЙТЕ ВАШИ МОДЕЛИ ЗДЕСЬ (обязательно!)
# Это нужно для автогенерации миграций
# Импортируйте все модели, чтобы Alembic их "увидел"
from database.models.base import Base
from database.models.user import User  # noqa: F401
# from database.models.base import Base

target_metadata = Base.metadata

# Остальной конфиг из alembic.ini
config = context.config

# Настройка логгеров (если есть)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 🔥 ПОЛУЧЕНИЕ DATABASE_URL ИЗ ВАШЕГО SETTINGS
# Вариант 1: через переменную окружения (просто)
# from os import getenv
# db_url = getenv("DATABASE_URL") or config.get_main_option("sqlalchemy.url")

# Вариант 2: через ваш settings-модуль (как в вашем проекте)
# Импортируем settings из вашего конфига
from config.settings import settings
db_url = str(settings.DATABASE_URL)

# Для примера используем fallback на alembic.ini
db_url = config.get_main_option("sqlalchemy.url")
if db_url and db_url.startswith("postgresql://"):
    # Заменяем psycopg2 на asyncpg для совместимости с вашим приложением
    db_url = db_url.replace("postgresql://", "postgresql+asyncpg://", 1)
config.set_main_option("sqlalchemy.url", db_url or "")


def run_migrations_offline() -> None:
    """Запуск миграций в 'оффлайн' режиме (без подключения к БД)."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,  # 🔥 Сравнивать типы колонок при автогенерации
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    """Настройка контекста для онлайн-миграций."""
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,  # 🔥 Важно для корректной автогенерации
        # Опционально: игнорировать таблицы, не описанные в моделях
        # include_name=lambda name, type_, parent: name in target_metadata.tables
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Асинхронный запуск миграций."""
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """Запуск миграций в 'онлайн' режиме (с подключением к БД)."""
    asyncio.run(run_async_migrations())


# Выбор режима
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()