from motor.motor_asyncio import (
    AsyncIOMotorClient,
    AsyncIOMotorCollection,
    AsyncIOMotorDatabase,
)

from app.config import settings

# One client for the lifetime of the process. Motor's client is already an
# internal connection pool, so this is meant to be created once and reused,
# never re-instantiated per-request.
client: AsyncIOMotorClient = AsyncIOMotorClient(settings.MONGO_URI)


def get_database() -> AsyncIOMotorDatabase:
    return client[settings.DB_NAME]


def get_dishes_collection() -> AsyncIOMotorCollection:
    return get_database()["dishes"]


async def ensure_indexes() -> None:
    """
    Create a unique index on dishId.

    Mongo's own `_id` is unique by default, but `_id` is an internal storage
    detail, not the identifier the assignment defines or the one the API and
    frontend address dishes by. Without a unique index on `dishId` itself,
    two documents could silently end up with the same business-level id —
    Mongo wouldn't object, but `GET /api/dishes` and the toggle endpoint
    would then be operating on an ambiguous key. The index turns that into
    a write-time error instead of a runtime bug.
    """
    collection = get_dishes_collection()
    await collection.create_index("dishId", unique=True)
