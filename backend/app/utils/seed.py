from sqlalchemy.orm import Session
from app.models.item import Item

SEED_ITEMS = [
    {"name": "Wireless Headphones", "description": "Noise cancelling over-ear headphones", "price": 89.99, "stock": 50, "category": "Electronics"},
    {"name": "Sunglasses UV400", "description": "Polarized UV protection sunglasses", "price": 24.99, "stock": 120, "category": "Fashion"},
    {"name": "Basketball", "description": "Official size indoor/outdoor basketball", "price": 34.99, "stock": 75, "category": "Sports"},
    {"name": "Coffee Table", "description": "Modern wooden coffee table 120cm", "price": 149.99, "stock": 20, "category": "Furniture"},
    {"name": "Running Shoes", "description": "Lightweight breathable running shoes", "price": 64.99, "stock": 90, "category": "Sports"},
    {"name": "Laptop Stand", "description": "Adjustable aluminum laptop stand", "price": 39.99, "stock": 60, "category": "Electronics"},
    {"name": "Yoga Mat", "description": "Non-slip 6mm thick yoga mat", "price": 29.99, "stock": 100, "category": "Sports"},
    {"name": "Sunscreen SPF50", "description": "Water resistant broad spectrum SPF50", "price": 14.99, "stock": 200, "category": "Health"},
    {"name": "Bluetooth Speaker", "description": "Portable waterproof bluetooth speaker", "price": 49.99, "stock": 45, "category": "Electronics"},
    {"name": "Table Lamp", "description": "LED dimmable bedside table lamp", "price": 32.99, "stock": 80, "category": "Home"},
    {"name": "Water Bottle 1L", "description": "Insulated stainless steel water bottle", "price": 19.99, "stock": 150, "category": "Sports"},
    {"name": "Mechanical Keyboard", "description": "RGB mechanical gaming keyboard", "price": 79.99, "stock": 35, "category": "Electronics"},
]

def seed_items(db: Session):
    count = db.query(Item).count()
    if count == 0:
        for item_data in SEED_ITEMS:
            db.add(Item(**item_data))
        db.commit()
        print(f"Seeded {len(SEED_ITEMS)} items.")
