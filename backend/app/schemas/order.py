from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.models.enums import OrderStatus

class OrderItemCreate(BaseModel):
    item_id: int
    quantity: int = 1

class OrderItemResponse(BaseModel):
    id: int
    item_id: int
    item_name: str
    quantity: int
    price_at_purchase: float
    class Config:
        from_attributes = True

class OrderResponse(BaseModel):
    id: int
    user_id: int
    status: OrderStatus
    shipping_address: Optional[str]
    total_price: float
    created_at: datetime
    order_items: List[OrderItemResponse] = []
    class Config:
        from_attributes = True

class PurchaseRequest(BaseModel):
    shipping_address: str
