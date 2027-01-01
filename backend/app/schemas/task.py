from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime, timezone

class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=2000)
    is_completed: bool = False
    due_date: datetime | None = None

    @field_validator("due_date")
    @classmethod
    def utc_due_date(cls, value):
        if value is not None and value.tzinfo is None:
            raise ValueError("Due date must specify a timezone")
        return value.astimezone(timezone.utc).replace(tzinfo=None) if value is not None else None

class Task(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    owner_id: int
    title: str
    description: str | None
    is_completed: bool
    due_date: datetime | None

    @field_validator("due_date", mode="before")
    @classmethod
    def serialize_utc(cls, value):
        if isinstance(value, datetime) and value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)
        return value

class TaskUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    is_completed: bool
