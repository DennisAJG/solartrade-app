from sqlalchemy.orm import Session
from app.modules.auth.models import User
from app.core.security import hash_password, verify_password, create_access_token

ALLOWED_REGISTER_ROLES = {"buyer", "seller"}

def register_user(db: Session, email: str, password: str, role: str):
    if role not in ALLOWED_REGISTER_ROLES:
        raise ValueError("Invalid role")    
    user = User(
        email=email,
        password_hash=hash_password(password),
        role=role
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.password_hash):
        return None
    token = create_access_token({"sub": str(user.id), "role": user.role})
    return token
