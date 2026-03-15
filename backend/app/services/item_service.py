import json
from fastapi import HTTPException
from app.repositories.item_repository import ItemRepository
from app.db.redis_client import redis_client

CACHE_KEY = "all_items"
CACHE_TTL = 300

class ItemService:
    def __init__(self, repo: ItemRepository):
        self.repo = repo

    def get_all(self):
        cached = redis_client.get(CACHE_KEY)
        if cached:
            return json.loads(cached)
        items = self.repo.get_all()
        result = [
            {"id": i.id, "name": i.name, "description": i.description,
             "price": i.price, "stock": i.stock, "category": i.category,
             "created_at": str(i.created_at)}
            for i in items
        ]
        redis_client.setex(CACHE_KEY, CACHE_TTL, json.dumps(result))
        return result

    def invalidate_cache(self):
        redis_client.delete(CACHE_KEY)

    def search(self, names=None, min_price=None, max_price=None, min_stock=None, max_stock=None):
        results = self.repo.search(names, min_price, max_price, min_stock, max_stock)
        if not results:
            raise HTTPException(status_code=404, detail="No items found matching your search criteria")
        return results

    def get_by_id(self, item_id):
        item = self.repo.get_by_id(item_id)
        if not item:
            raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
        return item
