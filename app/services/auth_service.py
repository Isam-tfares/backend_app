from typing import Optional, Dict
from datetime import timedelta
from app.core.security import verify_password, create_access_token, get_password_hash
from app.core.config import settings

# FAKE DATABASE - Dictionary of users
# In production, this would be replaced with actual database queries
FAKE_USERS_DB: Dict[str, dict] = {
    "admin": {
        "username": "admin",
        "email": "admin@example.com",
        "full_name": "Admin User",
        "hashed_password": get_password_hash("admin123"),
        "user_type": "admin",
        "is_active": True
    },
    "manager": {
        "username": "manager",
        "email": "manager@example.com",
        "full_name": "Manager User",
        "hashed_password": get_password_hash("manager123"),
        "user_type": "manager",
        "is_active": True
    },
    "user1": {
        "username": "user1",
        "email": "user1@example.com",
        "full_name": "Regular User",
        "hashed_password": get_password_hash("user123"),
        "user_type": "user",
        "is_active": True
    },
    "guest": {
        "username": "guest",
        "email": "guest@example.com",
        "full_name": "Guest User",
        "hashed_password": get_password_hash("guest123"),
        "user_type": "guest",
        "is_active": True
    }
}


def get_user(username: str) -> Optional[dict]:
    """
    Get user from fake database by username
    """
    if username in FAKE_USERS_DB:
        return FAKE_USERS_DB[username]
    return None


def authenticate_user(username: str, password: str) -> Optional[dict]:
    """
    Authenticate user with username and password
    Returns user dict if authentication successful, None otherwise
    """
    user = get_user(username)
    
    if not user:
        return None
    
    if not verify_password(password, user["hashed_password"]):
        return None
    
    if not user.get("is_active", True):
        return None
    
    return user


def create_user_token(user: dict) -> dict:
    """
    Create access token for user
    """
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    token_data = {
        "sub": user["username"],
        "user_type": user["user_type"]
    }
    
    access_token = create_access_token(
        data=token_data,
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,  # in seconds
        "user_type": user["user_type"]
    }