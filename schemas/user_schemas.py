from typing import Optional

from pydantic import BaseModel, ConfigDict


class UserCreateSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    telegram_id: int
    name: Optional[str] = None
    surname: Optional[str] = None
    username: Optional[str] = None
