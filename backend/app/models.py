from pydantic import BaseModel


class DishOut(BaseModel):
    dishId: str
    dishName: str
    imageUrl: str
    isPublished: bool


class ToggleResult(BaseModel):
    dish: DishOut
    message: str


def dish_to_out(doc: dict) -> DishOut:
    """
    Convert a raw Mongo document into a DishOut.

    Every document Motor returns carries Mongo's own `_id`, an ObjectId
    instance. ObjectId isn't JSON-serializable on its own, and FastAPI would
    raise when trying to encode it into a response. Since `_id` isn't part
    of DishOut's schema anyway, the simplest fix is to drop it before
    constructing the model rather than teaching Pydantic how to serialize it.
    """
    clean = {k: v for k, v in doc.items() if k != "_id"}
    return DishOut(**clean)
