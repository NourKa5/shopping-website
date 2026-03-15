from sqlalchemy.orm import Session, joinedload
from app.models.order import Order, OrderItem
from app.models.enums import OrderStatus

class OrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_temp_order(self, user_id: int):
        return self.db.query(Order).options(joinedload(Order.order_items)).filter(
            Order.user_id == user_id, Order.status == OrderStatus.TEMP).first()

    def get_user_orders(self, user_id: int):
        return self.db.query(Order).options(joinedload(Order.order_items)).filter(
            Order.user_id == user_id).order_by(Order.created_at.desc()).all()

    def get_by_id(self, order_id: int, user_id: int):
        return self.db.query(Order).options(joinedload(Order.order_items)).filter(
            Order.id == order_id, Order.user_id == user_id).first()

    def create(self, order: Order):
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def save(self, order: Order):
        self.db.commit()
        self.db.refresh(order)
        return order

    def add_order_item(self, order_item: OrderItem):
        self.db.add(order_item)
        self.db.flush()

    def delete_order_item(self, order_item: OrderItem):
        self.db.delete(order_item)
        self.db.flush()

    def delete(self, order: Order):
        self.db.delete(order)
        self.db.commit()
