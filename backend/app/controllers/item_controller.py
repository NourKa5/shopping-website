from sqlalchemy.orm import Session
from app.repositories.item_repository import ItemRepository
from app.services.item_service import ItemService

def _svc(db): return ItemService(ItemRepository(db))

def get_all_items(db: Session):
    return _svc(db).get_all()

def search_items(db, names=None, min_price=None, max_price=None, min_stock=None, max_stock=None):
    return _svc(db).search(names, min_price, max_price, min_stock, max_stock)

def get_item_by_id(item_id: int, db: Session):
    return _svc(db).get_by_id(item_id)
