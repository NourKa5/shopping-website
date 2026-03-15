from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService
from app.schemas.user import UserCreate, LoginRequest

def _svc(db): return UserService(UserRepository(db))

def register(data: UserCreate, db: Session):
    return _svc(db).register(data.first_name, data.last_name, data.email,
        data.phone, data.country, data.city, data.username, data.password)

def login(data: LoginRequest, db: Session):
    return _svc(db).login(data.username, data.password)

def get_me(user_id: int, db: Session):
    return _svc(db).get_by_id(user_id)

def delete_me(user_id: int, db: Session):
    return _svc(db).delete(user_id)
