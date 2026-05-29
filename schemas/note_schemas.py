from pydantic import BaseModel, ConfigDict


class NoteCreateSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    user_id: int
    title: str
