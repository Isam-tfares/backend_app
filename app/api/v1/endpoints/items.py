from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.api.deps import get_current_active_user
from app.core.permissions import require_admin, require_manager_or_admin, UserType

router = APIRouter()

# Fake items database
FAKE_ITEMS = [
    {"id": 1, "name": "Item 1", "description": "Public item", "owner": "admin"},
    {"id": 2, "name": "Item 2", "description": "Protected item", "owner": "manager"},
    {"id": 3, "name": "Item 3", "description": "Admin only item", "owner": "admin"},
]


@router.get("/", summary="Get all items (Public)")
async def get_items():
    """
    Get all items - Public endpoint (no authentication required)
    """
    return {"items": FAKE_ITEMS, "message": "This is a public endpoint"}


@router.get("/protected", summary="Get items (Authenticated users only)")
async def get_protected_items(current_user: dict = Depends(get_current_active_user)):
    """
    Get items - Requires authentication
    
    **Requires:** Any authenticated user
    """
    return {
        "items": FAKE_ITEMS,
        "message": f"Hello {current_user['username']}! You are authenticated as {current_user['user_type']}"
    }


@router.get("/manager", summary="Get items (Manager or Admin only)")
async def get_manager_items(
    current_user: dict = Depends(get_current_active_user),
    _: dict = Depends(require_manager_or_admin)
):
    """
    Get items - Requires Manager or Admin role
    
    **Requires:** user_type must be 'manager' or 'admin'
    """
    return {
        "items": FAKE_ITEMS,
        "message": f"Hello {current_user['username']}! You have manager/admin access",
        "user_type": current_user['user_type']
    }


@router.get("/admin", summary="Get items (Admin only)")
async def get_admin_items(
    current_user: dict = Depends(get_current_active_user),
    _: dict = Depends(require_admin)
):
    """
    Get items - Requires Admin role only
    
    **Requires:** user_type must be 'admin'
    """
    return {
        "items": FAKE_ITEMS,
        "message": f"Hello {current_user['username']}! You have admin access",
        "user_type": current_user['user_type'],
        "sensitive_data": "This is only visible to admins"
    }


@router.post("/", summary="Create item (Authenticated users)")
async def create_item(
    item_name: str,
    item_description: str,
    current_user: dict = Depends(get_current_active_user)
):
    """
    Create a new item - Requires authentication
    """
    new_item = {
        "id": len(FAKE_ITEMS) + 1,
        "name": item_name,
        "description": item_description,
        "owner": current_user["username"]
    }
    FAKE_ITEMS.append(new_item)
    
    return {
        "message": "Item created successfully",
        "item": new_item,
        "created_by": current_user["username"]
    }


@router.delete("/{item_id}", summary="Delete item (Admin only)")
async def delete_item(
    item_id: int,
    current_user: dict = Depends(get_current_active_user),
    _: dict = Depends(require_admin)
):
    """
    Delete an item - Requires Admin role
    """
    item = next((item for item in FAKE_ITEMS if item["id"] == item_id), None)
    
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    FAKE_ITEMS.remove(item)
    
    return {
        "message": "Item deleted successfully",
        "item": item,
        "deleted_by": current_user["username"]
    }