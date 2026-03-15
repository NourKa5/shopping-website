from pydantic import BaseModel
from datetime import datetime
from app.schemas.item import ItemResponse

class FavoriteResponse(BaseModel):
    id: int
    user_id: int
    item_id: int
    item: ItemResponse
    created_at: datetime
    class Config:
        from_attributes = True
