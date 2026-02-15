import os
from typing import TypedDict

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

PROGRESS_API_URL = os.getenv("PROGRESS_API_URL", "http://localhost:8001")


def _record_progress(action: str, count: int = 1) -> None:
    try:
        res = httpx.post(f"{PROGRESS_API_URL}/progress", json={"action": action, "count": count})
        print(f"Recorded progress: {action} (status: {res.status_code})")
    except httpx.HTTPError:
        print(f"Failed to record progress: {action} (progress app may be down)")
        pass  # fire-and-forget; don't break todo ops if progress app is down


class Todo(TypedDict):
    id: int
    title: str
    description: str
    done: bool


class CreateTodo(BaseModel):
    title: str
    description: str
    done: bool = False


class UpdateTodo(BaseModel):
    title: str
    description: str
    done: bool


todos: dict[int, Todo] = {}
next_id: int = 1


@app.post("/todos", status_code=201)
def create_todo(body: CreateTodo) -> Todo:
    global next_id
    todo = Todo(id=next_id, title=body.title, description=body.description, done=body.done)
    todos[next_id] = todo
    next_id += 1
    _record_progress("todo_created")
    return todo


@app.get("/todos")
def list_todos() -> list[Todo]:
    return list(todos.values())


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int) -> Todo:
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todos[todo_id]


@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, body: UpdateTodo) -> Todo:
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail="Todo not found")
    todos[todo_id] = Todo(id=todo_id, title=body.title, description=body.description, done=body.done)
    _record_progress("todo_updated")
    return todos[todo_id]


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int) -> dict[str, bool]:
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail="Todo not found")
    del todos[todo_id]
    _record_progress("todo_deleted")
    return {"ok": True}
