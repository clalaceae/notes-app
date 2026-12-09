from pydantic import BaseModel, Field
import db
# class NoteCreate(BaseModel):
#     content: str
#     tag_names: list[str] = Field(default_factory=list)
#     offset: 

def list_notes():
    conn = db.connect()
    try:
        return db.Notes(conn).list()
    finally:
        conn.close()

# def create_note(req: NoteCreate):
#     conn = connect(ac=False)
#     try:
#         Notes(conn).insert()
#     finally:
#         conn.commit()
#         conn.close()

