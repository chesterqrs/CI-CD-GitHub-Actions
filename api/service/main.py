from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="DevOps Delivery Lab API")

tasks = {}


class TaskCreate(BaseModel):
    title: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/tasks")
def get_tasks():
    return list(tasks.values())


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    task_id = max(tasks, default=0) + 1
    new_task = {
        "id": task_id,
        "title": task.title,
        "completed": False,
    }
    tasks[task_id] = new_task
    return new_task


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]

from pathlib import Path
from fastapi import Response
from fastapi.responses import FileResponse


@app.get("/", include_in_schema=False)
def web_interface():
    return FileResponse(
        Path(__file__).parent / "static" / "index.html"
    )


@app.patch("/tasks/{task_id}/toggle")
def toggle_task(task_id: int):
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    task["completed"] = not task["completed"]
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
    return Response(status_code=204)
