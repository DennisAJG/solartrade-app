from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.modules.auth.schemas import UserCreate, UserLogin, TokenResponse, UserPublic
from app.modules.auth.service import register_user, authenticate_user
from app.modules.auth.deps import get_current_user


router = APIRouter(prefix="/v1/auth", tags=["auth"])

@router.post("/register", response_model=UserPublic, status_code=201)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    try:
        return register_user(db, payload.email, payload.password, payload.role)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    

@router.post("/login", response_model=TokenResponse)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    token = authenticate_user(db, payload.email, payload.password)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return {"access_token": token}


@router.get("/me")
def me(user = Depends(get_current_user)):
    return {"id": str(user.id), "email": user.email, "role": user.role}
