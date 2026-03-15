from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import engine, Base
from app.routes import auth_routes, item_routes, order_routes, favorite_routes, chat_routes, ml_routes
from app.utils.seed import seed_items
from app.db.database import SessionLocal

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Shopping Website API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(item_routes.router)
app.include_router(order_routes.router)
app.include_router(favorite_routes.router)
app.include_router(chat_routes.router)
app.include_router(ml_routes.router)

@app.on_event("startup")
def startup():
    db = SessionLocal()
    try:
        seed_items(db)
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "Shopping API is running"}
