from fastapi import APIRouter, WebSocket

router = APIRouter()

@router.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: int):
    # No authenticated room membership exists; never accept or broadcast.
    await websocket.close(code=1008)
