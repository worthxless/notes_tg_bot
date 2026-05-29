import datetime as dt
from sqlalchemy import BigInteger, String, Boolean, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database.models.base import Base


class User(Base):
    __tablename__ = "users"  #  Convention: таблицы во множественном числе

    id: Mapped[int] = mapped_column(primary_key=True)  # auto_increment добавится сам в postgres
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, nullable=False)
    name: Mapped[str | None] = mapped_column(String(64), default=None)
    surname: Mapped[str | None] = mapped_column(String(64), default=None)
    username: Mapped[str | None] = mapped_column(String(32), default=None)
    is_banned: Mapped[bool] = mapped_column(Boolean, default=False)

    notes: Mapped[list["Note"]] = relationship(
        "Note",
        back_populates="user",
        lazy="select",
    )
    # created_at заполняется автоматически на уровне БД, не может быть NULL
    created_at: Mapped[dt.datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)

    def __repr__(self) -> str:
        return f"User(id={self.id}, telegram_id={self.telegram_id})"