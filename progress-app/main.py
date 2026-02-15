from datetime import datetime
from typing import TypedDict

from fastapi import FastAPI
from pydantic import BaseModel


class ProgressEntry(TypedDict):
    id: int
    action: str
    count: int
    timestamp: str


class CreateProgressEntry(BaseModel):
    action: str
    count: int


app = FastAPI()

entries: list[ProgressEntry] = []
_counter: int = 0


@app.post("/progress")
def record_progress(body: CreateProgressEntry) -> ProgressEntry:
    print(f"Received progress: {body.action} (count: {body.count})")
    global _counter
    _counter += 1
    entry = ProgressEntry(
        id=_counter,
        action=body.action,
        count=body.count,
        timestamp=datetime.now().isoformat(),
    )
    entries.append(entry)
    return entry


@app.get("/progress")
def list_progress() -> list[ProgressEntry]:
    return entries
