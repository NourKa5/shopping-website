from sqlalchemy.orm import Session
from app.repositories.order_repository import OrderRepository
from app.repositories.item_repository import ItemRepository
from app.services.order_service import OrderService

def _svc(db): return OrderService(OrderRepository(db), ItemRepository(db))

def add_item(user_id, item_id, quantity, db): return _svc(db).add_item(user_id, item_id, quantity)
def remove_item(user_id, item_id, db): return _svc(db).remove_item(user_id, item_id)
def purchase(user_id, address, db): return _svc(db).purchase(user_id, address)
def get_orders(user_id, db): return _svc(db).get_orders(user_id)
def get_order(order_id, user_id, db): return _svc(db).get_order(order_id, user_id)
def delete_temp(user_id, db): return _svc(db).delete_temp(user_id)
