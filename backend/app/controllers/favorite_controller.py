from sqlalchemy.orm import Session
from app.repositories.favorite_repository import FavoriteRepository
from app.repositories.item_repository import ItemRepository
from app.services.favorite_service import FavoriteService

def _svc(db): return FavoriteService(FavoriteRepository(db), ItemRepository(db))

def get_favorites(user_id, db): return _svc(db).get_all(user_id)
def add_favorite(user_id, item_id, db): return _svc(db).add(user_id, item_id)
def remove_favorite(user_id, item_id, db): return _svc(db).remove(user_id, item_id)
