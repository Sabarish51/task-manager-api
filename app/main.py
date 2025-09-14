from fastapi import FastAPI
from app.routers import auth, tasks, projects

app = FastAPI(title="Task Manager API", version="0.1.0")

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
