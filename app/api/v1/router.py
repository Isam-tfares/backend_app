from fastapi import APIRouter
from app.api.v1.endpoints import auth, items

# Create main API v1 router
api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"]
)

api_router.include_router(
    items.router,
    prefix="/items",
    tags=["Items"]
)