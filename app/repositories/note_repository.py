from app.schemas.note import Note

class NoteRepository:
	def __init__(self, db) -> None:
		self._db = db

	def get_by_id(self, note_id: str) -> Note | None:
		for note in self._db.notes:
			if note.id == note_id:
				return note
		return None

	def list(self) -> list[Note]:
		return self._db.notes

	def create(self, note: Note) -> Note:
		self._db.notes.append(note)
		return note

	def delete(self, note_id: str) -> Note | None:
		index = next(
			(i for i, note in enumerate(self._db.notes) if note.id == note_id),
			None
		)

		if index is None:
			return None

		return self._db.notes.pop(index)
