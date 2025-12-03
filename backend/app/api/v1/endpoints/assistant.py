from typing import Any

from fastapi import APIRouter, Depends, Body
from app.api import deps
from app.models.user import User
from app.services.ai_service import ai_service

router = APIRouter()

@router.post("/chat")
async def chat_with_agent(
    query: str = Body(..., embed=True),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Chat with the AI Agent.
    """
    response = await ai_service.run_agent(query)
    return {"response": response}
