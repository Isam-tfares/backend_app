from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.auth import Token, LoginRequest
from app.schemas.user import UserResponse
from app.services.auth_service import authenticate_user, create_user_token
from app.api.deps import get_current_active_user
from app.db.session import get_db

router = APIRouter()


@router.post("/login", response_model=Token, summary="Login to get access token")
async def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    """
    Login with username and password to get JWT access token
    
    **Available test users (password: password123):**
    - Username: `admin` - Role: Admin (Full system access)
    - Username: `supervisor1` - Role: Supervisor (Management access)
    - Username: `tech1` - Role: Technicien (Operational access)
    - Username: `reception1` - Role: Receptionniste (Limited access)
    """
    user = authenticate_user(db, credentials.username, credentials.password)
    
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
    return UserResponse(
        id=current_user["id"],
        username=current_user["username"],
        full_name=current_user["full_name"],
        email=current_user["email"],
        phone=current_user["phone"],
        role_name=current_user["role_name"],
        is_active=current_user["is_active"],
        last_login=None,  # Can be added if needed
        created_at=current_user.get("created_at")
    )


@router.post("/logout", summary="Logout (client-side)")
async def logout():
    """
    Logout endpoint (token invalidation should be handled client-side)
    
    Since we're using JWT tokens, the server doesn't maintain session state.
    The client should delete/invalidate the token on their side.
    """
    return {
        "message": "Logout successful. Please delete the token from client storage."
    }