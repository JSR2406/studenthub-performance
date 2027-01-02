from fastapi import APIRouter, Depends, HTTPException
from app.api import deps

router = APIRouter()

@router.post("/chat")
async def assistant_unavailable(user=Depends(deps.get_current_user)):
    raise HTTPException(status_code=503, detail="Assistant disabled until grounded, owner-isolated context is verified.")
