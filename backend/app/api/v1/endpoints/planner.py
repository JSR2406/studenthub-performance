from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.models.user import User
from app.models.task import Task
from app.schemas.task import TaskCreate, Task as TaskSchema, TaskUpdate

router = APIRouter()

@router.get("/", response_model=list[TaskSchema])
async def read_tasks(db: AsyncSession = Depends(deps.get_db),
                     skip: int = Query(default=0, ge=0, le=10000),
                     limit: int = Query(default=100, ge=1, le=100),
                     current_user: User = Depends(deps.get_current_user)):
    result = await db.execute(select(Task).where(Task.owner_id == current_user.id).order_by(Task.id).offset(skip).limit(limit))
    return result.scalars().all()

@router.post("/", response_model=TaskSchema, status_code=201)
async def create_task(task_in: TaskCreate, db: AsyncSession = Depends(deps.get_db),
                      current_user: User = Depends(deps.get_current_user)):
    task = Task(**task_in.model_dump(), owner_id=current_user.id)
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task

async def owned_task(task_id, user, db):
    task = (await db.execute(select(Task).where(Task.id == task_id, Task.owner_id == user.id))).scalar_one_or_none()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.get("/{task_id}", response_model=TaskSchema)
async def read_task(task_id: int, db: AsyncSession = Depends(deps.get_db), current_user: User = Depends(deps.get_current_user)):
    return await owned_task(task_id, current_user, db)

@router.patch("/{task_id}", response_model=TaskSchema)
async def update_task(task_id: int, task_in: TaskUpdate, db: AsyncSession = Depends(deps.get_db), current_user: User = Depends(deps.get_current_user)):
    task = await owned_task(task_id, current_user, db)
    task.is_completed = task_in.is_completed
    await db.commit()
    await db.refresh(task)
    return task

@router.delete("/{task_id}", status_code=204)
async def delete_task(task_id: int, db: AsyncSession = Depends(deps.get_db), current_user: User = Depends(deps.get_current_user)):
    task = await owned_task(task_id, current_user, db)
    await db.delete(task)
    await db.commit()
