from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.item import Item

class ItemRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Item).all()

    def get_by_id(self, item_id: int):
        return self.db.query(Item).filter(Item.id == item_id).first()

    def search(self, names=None, min_price=None, max_price=None, min_stock=None, max_stock=None):
        query = self.db.query(Item)
        if names:
            query = query.filter(or_(*[Item.name.ilike(f"%{n}%") for n in names]))
        if min_price is not None:
            query = query.filter(Item.price >= min_price)
        if max_price is not None:
            query = query.filter(Item.price <= max_price)
        if min_stock is not None:
            query = query.filter(Item.stock >= min_stock)
        if max_stock is not None:
            query = query.filter(Item.stock <= max_stock)
        return query.all()

    def update_stock(self, item: Item, new_stock: int):
        item.stock = new_stock
        self.db.commit()
        self.db.refresh(item)
        return item
