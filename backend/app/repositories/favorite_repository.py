from sqlalchemy.orm import Session, joinedload
from app.models.favorite import Favorite

class FavoriteRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_user(self, user_id: int):
        return self.db.query(Favorite).options(joinedload(Favorite.item)).filter(
            Favorite.user_id == user_id).all()

    def get(self, user_id: int, item_id: int):
        return self.db.query(Favorite).filter(
            Favorite.user_id == user_id, Favorite.item_id == item_id).first()

    def create(self, fav: Favorite):
        self.db.add(fav)
        self.db.commit()
        self.db.refresh(fav)
        return fav

    def delete(self, fav: Favorite):
        self.db.delete(fav)
        self.db.commit()
