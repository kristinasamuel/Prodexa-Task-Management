from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Request  # Added for rate limiter
from typing import Dict, Optional
from slowapi import Limiter
from slowapi.util import get_remote_address
from datetime import datetime
from sqlmodel import Session, select
from pydantic import BaseModel
from ..utils.jwt_utils import verify_clerk_token, TokenData
from ..services.auth_service import validate_token_standalone, create_validation_exception
from ..database.database import get_sync_session
from ..models.user_model import User, UserCreate

# Pydantic models for request/response
class LoginRequest(BaseModel):
    email: str
    password: str

class LoginResponse(BaseModel):
    token: str
    refresh_token: Optional[str] = None
    user: Dict[str, str]

class SignupRequest(BaseModel):
    email: str
    password: str
    name: Optional[str] = None

class SignupResponse(BaseModel):
    token: str
    refresh_token: Optional[str] = None
    user: Dict[str, str]

# Initialize rate limiter for auth endpoints
limiter = Limiter(key_func=get_remote_address)
router = APIRouter(tags=["auth"])

security = HTTPBearer()


@router.post("/validate",
             summary="Validate Clerk JWT Token",
             description="Validate a Clerk JWT token and return user information if valid.")
@limiter.limit("10/minute")  # Limit to 10 requests per minute per IP
async def validate_token_endpoint(request: Request, credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Validate a Clerk JWT token and return user information.

    Args:
        request: FastAPI request object (required for rate limiting)
        credentials: HTTP authorization credentials containing the JWT token

    Returns:
        dict: Validation result with user information if token is valid
    """
    token = credentials.credentials

    # Validate the token
    token_data = validate_token_standalone(token)

    if not token_data:
        return {
            "valid": False,
            "error": "Invalid token"
        }

    # Return token information
    return {
        "valid": True,
        "user_id": token_data.user_id,
        "email": token_data.email,
        "expires_at": token_data.expires_at.isoformat() if token_data.expires_at else None
    }


@router.get("/me",
            summary="Get Current User",
            description="Get information about the currently authenticated user using Clerk token.")
@limiter.limit("30/minute")  # Limit to 30 requests per minute per IP
async def get_current_user_endpoint(request: Request, credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Get information about the currently authenticated user.

    Args:
        request: FastAPI request object (required for rate limiting)
        credentials: HTTP authorization credentials containing the JWT token

    Returns:
        dict: Information about the authenticated user
    """
    token = credentials.credentials

    # Validate the token
    token_data = validate_token_standalone(token)

    if not token_data:
        raise create_validation_exception("Could not validate credentials")

    return {
        "user_id": token_data.user_id,
        "email": token_data.email,
        "expires_at": token_data.expires_at.isoformat() if token_data.expires_at else None
    }


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Dict[str, str]:
    """
    Get the current user from the Clerk JWT token in the Authorization header
    """
    token = credentials.credentials

    token_data = validate_token_standalone(token)
    if token_data is None:
        raise create_validation_exception("Could not validate credentials")

    # Return user information
    return {
        "user_id": token_data.user_id,
        "email": token_data.email,
        "token": token
    }


def get_user_id_from_header(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """
    Extract only the user ID from the token in the Authorization header
    """
    token = credentials.credentials
    token_data = validate_token_standalone(token)

    if token_data is None:
        raise create_validation_exception("Could not validate credentials")

    return token_data.user_id
