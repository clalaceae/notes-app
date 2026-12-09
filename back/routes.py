from fastapi import APIRouter
import services

notes_router = APIRouter(prefix="/api/notes", tags=["notes"])

@notes_router.get("/list")
def get_notes_list():
    notes = services.list_notes()
    return notes