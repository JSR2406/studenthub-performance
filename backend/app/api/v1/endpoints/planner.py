from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api import deps
from app.models.user import User
from app.models.task import Task
from app.schemas.task import TaskCreate, Task as TaskSchema

router = APIRouter()

@router.get("/", response_model=List[TaskSchema])
async def read_tasks(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Retrieve tasks.
    """
    # In a real app, filter by owner_id
    result = await db.execute(select(Task).filter(Task.owner_id == current_user.id).offset(skip).limit(limit))
    return result.scalars().all()

@router.post("/", response_model=TaskSchema)
async def create_task(
    *,
    db: AsyncSession = Depends(deps.get_db),
    task_in: TaskCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Create new task.
    """
    task = Task(**task_in.dict(), owner_id=current_user.id)
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task
