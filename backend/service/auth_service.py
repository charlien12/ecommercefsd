from sqlalchemy.orm import Session
from schema.user_schema import UserCreate
from models import users
from repository.auth_repository import AuthRepository
from core.security import hash_password, verify_password, create_access_token

class AuthService:
    def __init__(self, repo: AuthRepository):
        self.repo = repo

    def register_user(self, db: Session, user: UserCreate):
        hashed_pw = hash_password(user.password)
        db_user = users.User(username=user.username, email=user.email, hashed_password=hashed_pw)
        return self.repo.create_user(db, db_user)

    def authenticate_user(self, db: Session, username: str, password: str):
        user = self.repo.get_by_username(db, username)
        if not user or not verify_password(password, user.hashed_password):
            return None
        token = create_access_token({"sub": user.username})
        return token
