from datetime import datetime, timezone
from app.schemas.note import Note, CreateNote
import uuid

class NoteService:
	def __init__(self, repo):
		self._repo = repo

	def list(self) -> list[Note]:
		return self._repo.list()

	def get_note(self, note_id: str) -> Note:
		note = self._repo.get_by_id(note_id)

		if note is None:
			raise ValueError(f"Note with ID {note_id} not found")
		return note

	def create_note(self, payload: CreateNote) -> Note:
		note = Note(
			id=str(uuid.uuid4()),
			title=payload.title.strip(),
			body=payload.body,
			created_at=datetime.now(timezone.utc),
		)
		return self._repo.create(note)

	def delete_note(self, note_id: str) -> None:
		deleted_note = self._repo.delete(note_id)
		if deleted_note is None:
			raise ValueError(f"Note with ID {note_id} not found")
