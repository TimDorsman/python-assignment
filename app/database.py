from app.schemas.note import Note

class Database:
    def __init__(self) -> None:
        self.notes: list[Note] = []

database = Database()
