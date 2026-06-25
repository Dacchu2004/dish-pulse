import logging

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.websocket_manager import manager

logger = logging.getLogger("ws")

router = APIRouter()


@router.websocket("/ws/dishes")
async def dishes_websocket(websocket: WebSocket) -> None:
    await manager.connect(websocket)
    try:
        while True:
            # The client never sends anything meaningful here — this await
            # is purely what keeps the connection open. A handler that does
            # nothing but accept() and return would close the socket
            # immediately; receive_text() blocks until either a message
            # arrives or the client disconnects, which is exactly the
            # signal we need to clean up.
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
