from typing import Any, List

from fastapi import APIRouter, Depends, UploadFile, File, Form
from app.api import deps
from app.models.user import User
from app.services.rag_service import rag_service

router = APIRouter()

@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Upload a file to the Knowledge Vault.
    """
    content = await file.read()
    text_content = content.decode("utf-8") # Assuming text file for now
    
    metadata = {
        "filename": file.filename,
        "user_id": current_user.id,
        "type": "file"
    }
    
    doc_id = await rag_service.ingest_text(text_content, metadata)
    return {"id": doc_id, "filename": file.filename, "status": "ingested"}

@router.post("/search")
async def search_knowledge(
    query: str = Form(...),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Search the Knowledge Vault.
    """
    results = await rag_service.search(query)
    return results
