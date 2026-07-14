from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.websocket.connection_manager import manager

router = APIRouter(tags=["WebSocket"])


@router.websocket("/ws/jobs")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)

    try:
        while True:
            message = await websocket.receive_text()

            await websocket.send_json(
                {
                    "message": f"Received: {message}"
                }
            )

    except WebSocketDisconnect:
        manager.disconnect(websocket)