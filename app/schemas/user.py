from pydantic import BaseModel, Field
from typing import Optional


class UserBase(BaseModel):
    """Base user schema"""
    username: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    user_type: str


class UserResponse(UserBase):
    """User response schema (without password)"""
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "admin",
                "email": "admin@example.com",
                "full_name": "Admin User",
                "user_type": "admin",
                "is_active": True
            }
        }


class UserInDB(UserBase):
    """User in database schema (with hashed password)"""
    hashed_password: str
    is_active: bool = True