from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.order import OrderItemCreate, PurchaseRequest
from app.controllers import order_controller
from app.utils.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.get("/")
def get_orders(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    orders = order_controller.get_orders(current_user.id, db)
    result = []
    for o in orders:
        items = [{"item_id": oi.item_id, "item_name": oi.item.name if oi.item else "",
                  "quantity": oi.quantity, "price_at_purchase": oi.price_at_purchase}
                 for oi in o.order_items]
        result.append({"id": o.id, "status": o.status, "shipping_address": o.shipping_address,
                        "total_price": o.total_price, "created_at": str(o.created_at), "order_items": items})
    return result

@router.get("/{order_id}")
def get_order(order_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    o = order_controller.get_order(order_id, current_user.id, db)
    items = [{"item_id": oi.item_id, "item_name": oi.item.name if oi.item else "",
              "quantity": oi.quantity, "price_at_purchase": oi.price_at_purchase}
             for oi in o.order_items]
    return {"id": o.id, "status": o.status, "shipping_address": o.shipping_address,
            "total_price": o.total_price, "created_at": str(o.created_at), "order_items": items}

@router.post("/add-item")
def add_item(data: OrderItemCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return order_controller.add_item(current_user.id, data.item_id, data.quantity, db)

@router.delete("/remove-item/{item_id}")
def remove_item(item_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return order_controller.remove_item(current_user.id, item_id, db)

@router.post("/purchase")
def purchase(data: PurchaseRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return order_controller.purchase(current_user.id, data.shipping_address, db)

@router.delete("/temp")
def delete_temp(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return order_controller.delete_temp(current_user.id, db)
