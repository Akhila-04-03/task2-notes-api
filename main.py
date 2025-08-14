from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

notes = []
note_id = 1

class Note(BaseModel):
    title: str
    content: str

class NoteResponse(Note):
    id: int

@app.get("/")
def home():
    return {"message": "Welcome to Notes API"}

@app.post("/notes", response_model=NoteResponse)
def create_note(note: Note):
    global note_id
    new_note = note.dict()
    new_note["id"] = note_id
    note_id += 1
    notes.append(new_note)
    return new_note

@app.get("/notes", response_model=List[NoteResponse])
def get_notes():
    return notes

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for i, note in enumerate(notes):
        if note["id"] == note_id:
            notes.pop(i)
            return {"message": "Note deleted"}
    raise HTTPException(status_code=404, detail="Note not found")