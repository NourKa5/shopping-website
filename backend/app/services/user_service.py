from fastapi import HTTPException
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.utils.auth import hash_password, verify_password, create_access_token

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def register(self, first_name, last_name, email, phone, country, city, username, password):
        if self.repo.get_by_username(username):
            raise HTTPException(status_code=400, detail="Username already taken")
        if self.repo.get_by_email(email):
            raise HTTPException(status_code=400, detail="Email already registered")
        user = User(
            first_name=first_name, last_name=last_name, email=email,
            phone=phone, country=country, city=city,
            username=username, hashed_password=hash_password(password)
        )
        return self.repo.create(user)

    def login(self, username, password):
        user = self.repo.get_by_username(username)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(status_code=401, detail="Invalid username or password")
        token = create_access_token({"sub": str(user.id)})
        return {"access_token": token, "token_type": "bearer", "user": user}

    def get_by_id(self, user_id):
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    def delete(self, user_id):
        user = self.get_by_id(user_id)
        self.repo.delete(user)
        return {"message": "Account deleted successfully"}
