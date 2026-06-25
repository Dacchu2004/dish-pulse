import logging

from fastapi import APIRouter
from fastapi.responses import JSONResponse
from pymongo import ReturnDocument  # type: ignore

from app.database import get_dishes_collection
from app.models import dish_to_out

logger = logging.getLogger("dishes")

router = APIRouter()


@router.get("/dishes")
async def list_dishes():
    collection = get_dishes_collection()
    try:
        cursor = collection.find().sort("dishId", 1)
        docs = await cursor.to_list(length=None)
    except Exception:
        logger.exception("Failed to fetch dishes")
        return JSONResponse(
            status_code=500,
            content={"message": "Failed to fetch dishes"},
        )

    dishes = [dish_to_out(doc).model_dump() for doc in docs]
    return {"dishes": dishes}


@router.patch("/dishes/{dish_id}/toggle")
async def toggle_dish(dish_id: str):
    collection = get_dishes_collection()
    try:
        updated = await collection.find_one_and_update(
            {"dishId": dish_id},
            [{"$set": {"isPublished": {"$not": "$isPublished"}}}],
            return_document=ReturnDocument.AFTER,
        )
    except Exception:
        logger.exception(f"Failed to toggle dish {dish_id}")
        return JSONResponse(
            status_code=500,
            content={"message": "Failed to toggle dish"},
        )

    if updated is None:
        return JSONResponse(
            status_code=404,
            content={"message": f"No dish found with dishId {dish_id}"},
        )

    dish = dish_to_out(updated)
    return {"dish": dish.model_dump(), "message": "Status updated"}
