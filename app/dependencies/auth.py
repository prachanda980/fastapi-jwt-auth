from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
from jose import jwt, JWTError
from app.db.session import get_db
from app.core.config import SECRET_KEY, ALGORITHM
from app.core.exceptions import TokenInvalid, UserNotFound
from app.models.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db=Depends(get_db),
):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = int(payload["sub"])
    except JWTError:
        raise TokenInvalid()

    user = db.query(User).get(user_id)
    if not user:
        raise UserNotFound()
    return user
