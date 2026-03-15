import os
import joblib
import numpy as np
import pandas as pd
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.order import Order, OrderItem
from app.models.user import User

MODEL_PATH = "/app/ml_model/churn_model.pkl"

def predict_churn(user_id: int, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {"error": "User not found"}

    orders = db.query(Order).filter(Order.user_id == user_id).all()
    total_orders = len(orders)
    total_spent = sum(o.total_price for o in orders if o.total_price)
    avg_order_value = total_spent / total_orders if total_orders > 0 else 0

    features = np.array([[total_orders, total_spent, avg_order_value]])

    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0][1]
        will_churn = bool(prediction)
    else:
        will_churn = total_orders < 2
        probability = 0.8 if will_churn else 0.2

    return {
        "user_id": user_id,
        "username": user.username,
        "total_orders": total_orders,
        "total_spent": round(total_spent, 2),
        "avg_order_value": round(avg_order_value, 2),
        "churn_prediction": will_churn,
        "churn_probability": round(float(probability), 2),
        "insight": "High churn risk - consider sending a promotional offer!" if will_churn else "User is likely to return."
    }
