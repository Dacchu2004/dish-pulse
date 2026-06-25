import logging

from fastapi import WebSocket

logger = logging.getLogger("websocket_manager")


class ConnectionManager:
    def __init__(self) -> None:
        self.active: set[WebSocket] = set()

    async def connect(self, websocket: WebSocket) -> None:
        await websocket.accept()
        self.active.add(websocket)

    def disconnect(self, websocket: WebSocket) -> None:
        self.active.discard(websocket)

    async def broadcast(self, message: dict) -> None:
        """
        Send `message` to every connected client.

        Iterates over a *copy* of self.active rather than the live set.
        If sending to a socket raises (the client vanished mid-broadcast),
        we call disconnect(), which mutates self.active. Mutating a set
        while a `for` loop is iterating that same set raises
        `RuntimeError: Set changed size during iteration` in Python — taking
        a snapshot up front means later removals only touch the live set,
        never the list we're actually looping over.
        """
        for websocket in list(self.active):
            try:
                await websocket.send_json(message)
            except Exception:
                logger.info("Dropping a dead websocket connection during broadcast")
                self.disconnect(websocket)


# One shared instance for the whole app: main.py starts the change-stream
# watcher with it, and the /ws/dishes route connects/disconnects sockets on
# it. Living here (rather than being instantiated inside main.py) means
# both main.py and routers/ws.py can import the same object directly,
# without main.py and the router module needing to import each other.
manager = ConnectionManager()
