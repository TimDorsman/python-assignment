from fastapi import APIRouter, HTTPException, status

from app.schemas.note import CreateNote, Note
from app.repositories.note_repository import NoteRepository
from app.services.note_service import NoteService
from app.database import database

router = APIRouter(prefix="/notes", tags=["notes"])
repository = NoteRepository(database)
service = NoteService(repository)

@router.get("", response_model=list[Note])
def list() -> list[Note]:
    return service.list()

@router.get("/{note_id}", response_model=Note)
def get_note(note_id: str) -> Note:
    try:
        return service.get_note(note_id)
    except ValueError as exception:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exception)) from exception

@router.post("", response_model=Note, status_code=status.HTTP_201_CREATED)
def create_note(payload: CreateNote) -> Note:
    return service.create_note(payload)

@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: str) -> None:
    try:
        service.delete_note(note_id)
    except ValueError as exception:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exception)) from exception
