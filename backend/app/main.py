import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.change_stream import watch_dishes
from app.config import settings
from app.database import client, ensure_indexes
from app.routers.dishes import router as dishes_router
from app.routers.ws import router as ws_router
from app.websocket_manager import manager


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await ensure_indexes()
    watcher_task = asyncio.create_task(watch_dishes(manager))

    yield

    # Shutdown
    watcher_task.cancel()
    try:
        await watcher_task
    except asyncio.CancelledError:
        pass
    client.close()


app = FastAPI(lifespan=lifespan, title="Nosh Dish Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.CORS_ORIGIN],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(dishes_router, prefix="/api")
app.include_router(ws_router)


@app.get("/")
async def root():
    return {"message": "Nosh Dish Dashboard API running"}
