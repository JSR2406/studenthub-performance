from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class TaskBase(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = False
    due_date: Optional[datetime] = None

class TaskCreate(TaskBase):
    title: str

class TaskUpdate(TaskBase):
    pass

class TaskInDBBase(TaskBase):
    id: Optional[int] = None
    owner_id: Optional[int] = None

    class Config:
        orm_mode = True

class Task(TaskInDBBase):
    pass
