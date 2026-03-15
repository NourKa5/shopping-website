from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.controllers import favorite_controller
from app.utils.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/favorites", tags=["Favorites"])

@router.get("/")
def get_favorites(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    favs = favorite_controller.get_favorites(current_user.id, db)
    return [{"id": f.id, "item_id": f.item_id, "item_name": f.item.name,
             "price": f.item.price, "stock": f.item.stock, "category": f.item.category}
            for f in favs]

@router.post("/{item_id}")
def add(item_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return favorite_controller.add_favorite(current_user.id, item_id, db)

@router.delete("/{item_id}")
def remove(item_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return favorite_controller.remove_favorite(current_user.id, item_id, db)
