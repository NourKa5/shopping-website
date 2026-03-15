from fastapi import HTTPException
from app.models.favorite import Favorite
from app.repositories.favorite_repository import FavoriteRepository
from app.repositories.item_repository import ItemRepository

class FavoriteService:
    def __init__(self, fav_repo: FavoriteRepository, item_repo: ItemRepository):
        self.fav_repo = fav_repo
        self.item_repo = item_repo

    def get_all(self, user_id):
        return self.fav_repo.get_by_user(user_id)

    def add(self, user_id, item_id):
        item = self.item_repo.get_by_id(item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        if self.fav_repo.get(user_id, item_id):
            raise HTTPException(status_code=409, detail="Item already in favorites")
        fav = Favorite(user_id=user_id, item_id=item_id)
        self.fav_repo.create(fav)
        return {"message": f"✅ {item.name} added to favorites!"}

    def remove(self, user_id, item_id):
        fav = self.fav_repo.get(user_id, item_id)
        if not fav:
            raise HTTPException(status_code=404, detail="Item not in favorites")
        self.fav_repo.delete(fav)
        return {"message": "✅ Removed from favorites"}
