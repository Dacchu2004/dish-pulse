import asyncio
import logging

from app.database import get_dishes_collection
from app.models import dish_to_out
from app.websocket_manager import ConnectionManager

logger = logging.getLogger("change_stream")


async def watch_dishes(manager: ConnectionManager) -> None:
    """
    Watch the dishes collection for any change and broadcast it.

    full_document="updateLookup" is required because, by default, an update
    change-stream event only carries the *diff* (which fields changed) under
    `updateDescription` — to render a dish card you'd have to manually patch
    that diff onto whatever state you last knew, which is fragile and stops
    working correctly the moment a client missed an earlier event.
    `updateLookup` tells MongoDB to fetch and attach the complete current
    document on every event, so the broadcast payload is always a full,
    ready-to-render dish, regardless of what changed or who changed it.
    """
    try:
        collection = get_dishes_collection()
        async with collection.watch(full_document="updateLookup") as stream:
            async for change in stream:
                full_doc = change.get("fullDocument")
                if full_doc:
                    await manager.broadcast(
                        {
                            "type": "dish_updated",
                            "dish": dish_to_out(full_doc).model_dump(),
                        }
                    )
    except asyncio.CancelledError:
        pass
