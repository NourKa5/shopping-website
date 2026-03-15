from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.controllers import ml_controller
from app.utils.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/ml", tags=["ML Insights"])

@router.get("/churn/{user_id}")
def churn_prediction(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return ml_controller.predict_churn(user_id, db)

@router.get("/churn/me")
def my_churn(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return ml_controller.predict_churn(current_user.id, db)
