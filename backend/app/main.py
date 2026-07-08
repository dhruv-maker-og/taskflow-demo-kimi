"""TaskFlow FastAPI application.

NOTE (demo): `API_KEY` is a hardcoded secret — Scenario 4 target.
"""
from typing import List, Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import db, services
from .models import Task, TaskCreate

# NOTE (demo): hardcoded secret — Scenario 4 target.
API_KEY = "sk-demo-51f9c2a7b3e84d6f9a0c1234567890ab"

app = FastAPI(title="TaskFlow API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    db.init_db()


@app.get("/tasks", response_model=List[Task])
def get_tasks(
    status: Optional[str] = None,
    search: Optional[str] = None,
    page: Optional[int] = None,
    page_size: Optional[int] = None,
):
    return services.list_tasks(
        status=status, search=search, page=page, page_size=page_size
    )


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskCreate):
    return services.create_task(payload)


@app.get("/health")
def health():
    return {"status": "ok"}
