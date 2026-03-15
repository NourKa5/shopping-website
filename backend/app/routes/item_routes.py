from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from app.db.database import get_db
from app.controllers import item_controller

router = APIRouter(prefix="/items", tags=["Items"])

@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return item_controller.get_all_items(db)

@router.get("/search")
def search(
    names: Optional[str] = Query(None, description="Comma-separated names"),
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    min_stock: Optional[int] = None,
    max_stock: Optional[int] = None,
    db: Session = Depends(get_db)
):
    name_list = [n.strip() for n in names.split(",")] if names else None
    return item_controller.search_items(db, name_list, min_price, max_price, min_stock, max_stock)

@router.get("/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_db)):
    return item_controller.get_item_by_id(item_id, db)
