from sqlalchemy.orm import Session
from models import users

class AuthRepository:
    def create_user(self, db: Session, user: users.User):
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def get_by_email(self, db: Session, email: str):
        return db.query(users.User).filter(users.User.email == email).first()

    def get_by_username(self, db: Session, username: str):
        return db.query(users.User).filter(users.User.username == username).first()
