from sqlalchemy.orm import Session
from models.user import User
from core.security import hash_password, verify_password
from core.exceptions import UserNotFound, InvalidCredentials

def register_user(db: Session, email: str, password: str):
    user = User(email=email, password=hash_password(password))
    db.add(user)
    db.commit()
    return user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise UserNotFound()
    if not verify_password(password, user.password):
        raise InvalidCredentials()
    return user
