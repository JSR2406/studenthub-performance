from fastapi import APIRouter, Depends, HTTPException
from app.api import deps

router = APIRouter()

@router.get("/")
async def get_integrations(user=Depends(deps.get_current_user)):
    return []

@router.post("/google/connect")
@router.post("/github/connect")
async def integration_unavailable(user=Depends(deps.get_current_user)):
    raise HTTPException(status_code=503, detail="Integration unavailable; no OAuth account is connected.")
