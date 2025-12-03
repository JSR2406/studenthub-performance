from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.user import User
from app.services.integration_service import integration_service

router = APIRouter()

@router.get("/", response_model=List[str])
async def get_integrations(
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Get list of active integrations for the current user.
    """
    # Mock response for now
    return ["google_drive", "github"]

@router.post("/google/connect")
async def connect_google(
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Connect Google Drive account.
    """
    # In a real app, this would return an OAuth URL or handle the auth code.
    return {"auth_url": "https://accounts.google.com/o/oauth2/v2/auth?..."}

@router.post("/github/connect")
async def connect_github(
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Connect GitHub account.
    """
    return {"auth_url": "https://github.com/login/oauth/authorize?..."}
