from enum import Enum
from typing import List
from fastapi import HTTPException, status


class RoleType(str, Enum):
    """Role types in the system"""
    ADMIN = "admin"
    SUPERVISOR = "supervisor"
    TECHNICIEN = "technicien"
    RECEPTIONNISTE = "receptionniste"


class PermissionChecker:
    """Check if user has required permissions"""
    
    def __init__(self, allowed_roles: List[RoleType]):
        self.allowed_roles = allowed_roles
    
    def __call__(self, current_user: dict):
        role_name = current_user.get("role_name")
        
        if role_name not in [role.value for role in self.allowed_roles]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Required roles: {[role.value for role in self.allowed_roles]}"
            )
        
        return current_user


# Permission decorators for common use cases
def require_admin(current_user: dict):
    """Require admin role"""
    checker = PermissionChecker([RoleType.ADMIN])
    return checker(current_user)


def require_supervisor_or_admin(current_user: dict):
    """Require supervisor or admin role"""
    checker = PermissionChecker([RoleType.ADMIN, RoleType.SUPERVISOR])
    return checker(current_user)


def require_staff(current_user: dict):
    """Require admin, supervisor, or technicien"""
    checker = PermissionChecker([RoleType.ADMIN, RoleType.SUPERVISOR, RoleType.TECHNICIEN])
    return checker(current_user)


def require_authenticated(current_user: dict):
    """Require any authenticated user"""
    checker = PermissionChecker([RoleType.ADMIN, RoleType.SUPERVISOR, RoleType.TECHNICIEN, RoleType.RECEPTIONNISTE])
    return checker(current_user)