from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Task Management API")

# --- Models ---
class Task(BaseModel):
    id: int
    title: str
    description: str
    completed: bool = False

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

# --- In-memory Database ---
tasks_db: List[Task] = []

# --- Endpoints ---

@app.get("/tasks", response_model=List[Task])
async def get_tasks():
    # Returns all tasks in the list.
    return tasks_db

@app.get("/task/{task_id}", response_model=Task) 
async def get_task_by_id(task_id: int): 
    for task in tasks_db:
        if task.id == task_id: 
            return task
    
    # If the loop finishes without finding anything, raise an error
    raise HTTPException(status_code=404, detail="Task not found")

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
async def create_task(task: Task):
    # Adds a new task. Returns 400 if the ID already exists.
    if any(t.id == task.id for t in tasks_db):
        raise HTTPException(status_code=400, detail="Task with this ID already exists.")
    
    tasks_db.append(task)
    return task

@app.put("/tasks/{task_id}", response_model=Task)
async def update_task(task_id: int, updated_task: TaskUpdate):
    # Updates an existing task. Returns 404 if not found.
    for task in tasks_db:
        if task.id == task_id:
            # Update only the fields provided in the request body
            if updated_task.title is not None:
                task.title = updated_task.title
            if updated_task.description is not None:
                task.description = updated_task.description
            if updated_task.completed is not None:
                task.completed = updated_task.completed
            return task
            
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    # Deletes a task by its ID.
    for index, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db.pop(index)
            return {"message": f"Task {task_id} deleted successfully"}
            
    raise HTTPException(status_code=404, detail="Task not found")