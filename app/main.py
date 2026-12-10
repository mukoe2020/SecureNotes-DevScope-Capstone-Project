
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.database import get_connection


app = FastAPI(
    title="SecureNotes API",
    description="A simple API for managing personal notes.",
    version="1.0.0"
)


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=5000)


class Note(NoteCreate):
    id: int


@app.get("/")
def root():
    return {
        "message": "Welcome to SecureNotes API",
        "status": "running"
    }


@app.post("/notes", response_model=Note, status_code=201)
def create_note(note: NoteCreate):
    connection = get_connection()

    cursor = connection.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)",
        (note.title, note.content)
    )

    connection.commit()

    new_note = Note(
        id=cursor.lastrowid,
        title=note.title,
        content=note.content
    )

    connection.close()

    return new_note


@app.get("/notes", response_model=list[Note])
def get_notes():
    connection = get_connection()

    rows = connection.execute(
        "SELECT * FROM notes"
    ).fetchall()

    connection.close()

    return [Note(**dict(row)) for row in rows]


@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int):
    connection = get_connection()

    row = connection.execute(
        "SELECT * FROM notes WHERE id = ?",
        (note_id,)
    ).fetchone()

    connection.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Note not found")

    return Note(**dict(row))


@app.put("/notes/{note_id}", response_model=Note)
def update_note(note_id: int, updated_note: NoteCreate):
    connection = get_connection()

    cursor = connection.execute(
        "UPDATE notes SET title = ?, content = ? WHERE id = ?",
        (updated_note.title, updated_note.content, note_id)
    )

    connection.commit()

    if cursor.rowcount == 0:
        connection.close()
        raise HTTPException(status_code=404, detail="Note not found")

    row = connection.execute(
        "SELECT * FROM notes WHERE id = ?",
        (note_id,)
    ).fetchone()

    connection.close()

    return Note(**dict(row))


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )

    connection.commit()

    if cursor.rowcount == 0:
        connection.close()
        raise HTTPException(status_code=404, detail="Note not found")

    connection.close()

    return {
        "message": "Note deleted successfully",
        "note_id": note_id
    }



