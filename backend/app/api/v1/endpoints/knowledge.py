from fastapi import APIRouter, Depends, HTTPException
from app.api import deps

router = APIRouter()

@router.post("/upload")
@router.post("/search")
async def knowledge_unavailable(user=Depends(deps.get_current_user)):
    raise HTTPException(status_code=503, detail="Knowledge vault disabled until owner-isolated retrieval and private document storage are verified.")
