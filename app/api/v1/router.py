from fastapi import APIRouter
from app.api.v1.endpoints import auth

# Create main API v1 router
api_router = APIRouter()

# Include authentication router
api_router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"]
)