from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import hash_password, verify_password
from app.core.exceptions import UserNotFound, InvalidCredentials, UserAlreadyExistsException

def register_user(db: Session, email: str, password: str):
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise UserAlreadyExistsException(email)
    
    user = User(email=email, password=hash_password(password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise UserNotFound()
    if not verify_password(password, user.password):
        raise InvalidCredentials()
    return user
