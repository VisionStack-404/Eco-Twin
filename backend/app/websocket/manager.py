"""WebSocket connection manager for real-time traffic and environmental streams."""

from typing import Dict, List
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

ws_router = APIRouter(tags=["WebSockets"])


class ConnectionManager:
    """Manages active WebSocket connections per channel."""

    def __init__(self) -> None:
        self.channels: Dict[str, List[WebSocket]] = {"traffic": [], "environment": []}

    async def connect(self, channel: str, websocket: WebSocket) -> None:
        await websocket.accept()
        self.channels.setdefault(channel, []).append(websocket)

    def disconnect(self, channel: str, websocket: WebSocket) -> None:
        if channel in self.channels and websocket in self.channels[channel]:
            self.channels[channel].remove(websocket)

    async def broadcast(self, channel: str, message: dict) -> None:
        for connection in list(self.channels.get(channel, [])):
            await connection.send_json(message)


manager = ConnectionManager()


@ws_router.websocket("/ws/traffic")
async def traffic_stream(websocket: WebSocket) -> None:
    await manager.connect("traffic", websocket)
    try:
        while True:
            data = await websocket.receive_json()
            await manager.broadcast("traffic", {"channel": "traffic", "data": data})
    except WebSocketDisconnect:
        manager.disconnect("traffic", websocket)


@ws_router.websocket("/ws/environment")
async def environment_stream(websocket: WebSocket) -> None:
    await manager.connect("environment", websocket)
    try:
        while True:
            data = await websocket.receive_json()
            await manager.broadcast("environment", {"channel": "environment", "data": data})
    except WebSocketDisconnect:
        manager.disconnect("environment", websocket)
