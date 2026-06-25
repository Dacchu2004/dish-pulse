import asyncio
import json
import logging
from pathlib import Path

from app.database import get_dishes_collection

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("seed")

# backend/app/seed.py -> backend/app -> backend -> backend/data/dish-assignment.json
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "dish-assignment.json"


async def seed_dishes() -> None:
    collection = get_dishes_collection()

    existing_count = await collection.count_documents({})
    if existing_count > 0:
        logger.info("Dishes already seeded, skipping")
        return

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        dishes = json.load(f)

    result = await collection.insert_many(dishes)
    logger.info(f"Seeded {len(result.inserted_ids)} dishes")


if __name__ == "__main__":
    asyncio.run(seed_dishes())
