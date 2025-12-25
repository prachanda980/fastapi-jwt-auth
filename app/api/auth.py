from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserLogin
from app.db.session import get_db
from app.services.auth_service import register_user, authenticate_user
from app.core.security import create_access_token
from app.dependencies.auth import get_current_user
router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
def register(data: UserCreate, db: Session = Depends(get_db)):
    user = register_user(db, data.email, data.password)
    return {"success": True, "id": user.id}

@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    user = authenticate_user(db, data.email, data.password)
    token = create_access_token(user.id)
    return {"access_token": token, "token_type": "bearer"}

@router.get("/me")
def get_my_profile(current_user=Depends(get_current_user)):
    return {
        "success": True,
        "user": {
            "id": current_user.id,
            "email": current_user.email,
            "is_active": current_user.is_active,
        }
    }
