from datetime import datetime
from typing import Annotated
from pydantic import BaseModel, StringConstraints

class CreateNote(BaseModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=80)]
    body: str | None = None


class Note(BaseModel):
    id: str
    title: str
    body: str | None = None
    created_at: datetime
