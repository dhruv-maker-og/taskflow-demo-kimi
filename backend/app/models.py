"""Pydantic v1 models for TaskFlow.

NOTE (demo): these models deliberately use Pydantic v1 idioms
(`@validator`, `class Config: orm_mode`). They are the target of
Scenario 6 (migrate to Pydantic v2).
"""
from datetime import date
from typing import Optional

from pydantic import BaseModel, validator

ALLOWED_STATUS = {"todo", "in_progress", "done"}
ALLOWED_PRIORITY = {"low", "medium", "high"}


class TaskBase(BaseModel):
    title: str
    status: str = "todo"
    priority: str = "medium"
    due_date: Optional[date] = None

    @validator("status")
    def validate_status(cls, value):
        if value not in ALLOWED_STATUS:
            raise ValueError(f"status must be one of {sorted(ALLOWED_STATUS)}")
        return value

    @validator("priority")
    def validate_priority(cls, value):
        if value not in ALLOWED_PRIORITY:
            raise ValueError(f"priority must be one of {sorted(ALLOWED_PRIORITY)}")
        return value


class TaskCreate(TaskBase):
    pass


class Task(TaskBase):
    id: int

    class Config:
        orm_mode = True
