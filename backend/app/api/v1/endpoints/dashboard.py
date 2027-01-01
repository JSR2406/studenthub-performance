from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.models.user import User
from app.models.task import Task

router = APIRouter()

@router.get("/stats")
async def get_dashboard_stats(current_user: User = Depends(deps.get_current_user),
                              db: AsyncSession = Depends(deps.get_db)):
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    own = Task.owner_id == current_user.id
    pending = Task.is_completed.is_(False)
    async def count(*filters):
        return int((await db.execute(select(func.count(Task.id)).where(own, *filters))).scalar_one())
    # No grading, study-session telemetry or attendance data model exists.
    return {
        "source": "authenticated_owner_tasks",
        "pending_tasks": await count(pending),
        "completed_tasks": await count(Task.is_completed.is_(True)),
        "tasks_due_next_7_days": await count(pending, Task.due_date >= now, Task.due_date <= now + timedelta(days=7)),
        "gpa": None, "gpa_change": None, "study_hours": None,
        "academic_metrics_status": "not_available",
        "recent_activity": [],
    }
