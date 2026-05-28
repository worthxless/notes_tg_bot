from functools import lru_cache
from pathlib import Path

from pydantic import PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    BOT_TOKEN: str

    DATABASE_URL: PostgresDsn

    LOG_LEVEL: str
    LOG_FILE: str
    LOG_DATE_FORMAT: str

    @property
    def DATABASE_URL_STR(self) -> str:
        return str(self.DATABASE_URL)

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",  # Имя файла
        env_file_encoding="utf-8",  # Кодировка
        case_sensitive=False,  # Игнорировать регистр ключей в .env (BOT_TOKEN == bot_token)
        extra="ignore"  # Игнорировать лишние переменные в .env, которых нет в классе
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
