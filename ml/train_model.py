"""
Supervised Learning Model: Customer Churn Prediction
Run this script once to train and save the model.
Usage: python train_model.py
"""
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os

df = pd.read_csv("churn_dataset.csv")

X = df[["total_orders", "total_spent", "avg_order_value"]]
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("Model Performance:")
print(classification_report(y_test, y_pred))

os.makedirs("../backend/ml_model", exist_ok=True)
joblib.dump(model, "../backend/ml_model/churn_model.pkl")
print("Model saved to ../backend/ml_model/churn_model.pkl")
