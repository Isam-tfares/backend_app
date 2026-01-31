from enum import Enum
from typing import List
from fastapi import HTTPException, status


class UserType(str, Enum):
    """User types/roles in the system"""
    ADMIN = "admin"
    MANAGER = "manager"
    USER = "user"
    GUEST = "guest"


class PermissionChecker:
    """Check if user has required permissions"""
    
    def __init__(self, allowed_roles: List[UserType]):
        self.allowed_roles = allowed_roles
    
    def __call__(self, user: dict):
        user_type = user.get("user_type")
        
        if user_type not in self.allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Required roles: {[role.value for role in self.allowed_roles]}"
            )
        
        return user


# Permission decorators for common use cases
def require_admin(user: dict):
    """Require admin role"""
    checker = PermissionChecker([UserType.ADMIN])
    return checker(user)


def require_manager_or_admin(user: dict):
    """Require manager or admin role"""
    checker = PermissionChecker([UserType.ADMIN, UserType.MANAGER])
    return checker(user)


def require_authenticated(user: dict):
    """Require any authenticated user"""
    checker = PermissionChecker([UserType.ADMIN, UserType.MANAGER, UserType.USER, UserType.GUEST])
    return checker(user)