from typing import Optional
from datetime import timedelta, datetime
from sqlalchemy.orm import Session
from app.core.security import verify_password, create_access_token
from app.core.config import settings
from app.models.personnel import Personnel
from app.models.role import Role


def get_user_by_username(db: Session, username: str) -> Optional[Personnel]:
    """
    Get user from database by username
    """
    return db.query(Personnel).filter(Personnel.username == username).first()


def authenticate_user(db: Session, username: str, password: str) -> Optional[dict]:
    """
    Authenticate user with username and password
    Returns user dict if authentication successful, None otherwise
    """
    user = get_user_by_username(db, username)
    
    if not user:
        return None
    
    if not verify_password(password, user.password):
        return None
    
    if not user.is_active:
        return None
    
    # Get role information
    role = db.query(Role).filter(Role.id == user.role_type).first()
    
    if not role:
        return None
    
    # Update last login
    user.last_login = datetime.utcnow()
    db.commit()
    
    # Return user data with role
    return {
        "id": user.id,
        "username": user.username,
        "full_name": user.full_name,
        "email": user.email,
        "phone": user.phone,
        "role_id": role.id,
        "role_name": role.role_name,
        "is_active": user.is_active,
        "last_login": user.last_login,
        "created_at": user.created_at
    }


def create_user_token(user: dict) -> dict:
    """
    Create access token for user
    """
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    token_data = {
        "sub": user["username"],
        "user_id": user["id"],
        "role_name": user["role_name"]
    }
    
    access_token = create_access_token(
        data=token_data,
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,  # in seconds
        "user_info": {
            "id": user["id"],
            "username": user["username"],
            "full_name": user["full_name"],
            "email": user["email"],
            "role_name": user["role_name"]
        }
    }