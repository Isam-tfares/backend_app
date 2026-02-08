from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema"""
    username: str
    full_name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None


class UserResponse(UserBase):
    """User response schema (without password)"""
    id: int
    role_name: str
    is_active: bool
    last_login: Optional[datetime] = None
    created_at: datetime
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "username": "admin",
                "full_name": "Admin User",
                "email": "admin@lgc.com",
                "phone": "0123456789",
                "role_name": "admin",
                "is_active": True,
                "last_login": "2026-02-07T10:30:00",
                "created_at": "2026-01-01T00:00:00"
            }
        }