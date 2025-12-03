from typing import Any
from fastapi import APIRouter, Depends
from app.api import deps
from app.schemas.user import User

router = APIRouter()

@router.get("/stats")
async def get_dashboard_stats(
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get current user dashboard statistics.
    """
    # In a real app, we would query the database for these stats.
    # For now, we'll return mock data based on the user.
    return {
        "gpa": 3.8,
        "gpa_change": 0.2,
        "pending_assignments": 4,
        "assignments_due_soon": 2,
        "study_hours": 12.5,
        "study_goal": 15,
        "recent_activity": [
            {
                "id": 1,
                "type": "assignment",
                "title": "Completed Assignment: Calculus II",
                "time": "2 hours ago",
                "score": "+95%"
            },
            {
                "id": 2,
                "type": "study",
                "title": "Study Session: Physics",
                "time": "5 hours ago",
                "score": "2h"
            },
            {
                "id": 3,
                "type": "quiz",
                "title": "Quiz: History 101",
                "time": "1 day ago",
                "score": "88%"
            }
        ]
    }
