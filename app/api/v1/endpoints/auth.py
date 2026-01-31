from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.auth import Token, LoginRequest
from app.schemas.user import UserResponse
from app.services.auth_service import authenticate_user, create_user_token
from app.api.deps import get_current_active_user

router = APIRouter()


@router.post("/login", response_model=Token, summary="Login to get access token")
async def login(credentials: LoginRequest):
    """
    Login with username and password to get JWT access token
    
    **Available test users:**
    - Username: `admin`, Password: `admin123`, Type: `admin`
    - Username: `manager`, Password: `manager123`, Type: `manager`
    - Username: `user1`, Password: `user123`, Type: `user`
    - Username: `guest`, Password: `guest123`, Type: `guest`
    """
    user = authenticate_user(credentials.username, credentials.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token_response = create_user_token(user)
    
    return token_response


@router.post("/login-form", response_model=Token, summary="Login with form data")
async def login_form(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    OAuth2 compatible login with form data (for Swagger UI)
    
    This endpoint is used by Swagger UI's "Authorize" button
    """
    user = authenticate_user(form_data.username, form_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token_response = create_user_token(user)
    
    return token_response


@router.get("/me", response_model=UserResponse, summary="Get current user info")
async def get_me(current_user: dict = Depends(get_current_active_user)):
    """
    Get current authenticated user information
    
    **Requires:** Valid JWT token in Authorization header
    """
    # Remove sensitive data
    user_response = {
        "username": current_user["username"],
        "email": current_user.get("email"),
        "full_name": current_user.get("full_name"),
        "user_type": current_user["user_type"],
        "is_active": current_user.get("is_active", True)
    }
    
    return user_response