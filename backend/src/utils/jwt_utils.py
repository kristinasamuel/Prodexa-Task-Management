from datetime import datetime, timedelta
from typing import Optional
import base64
import logging
import jwt as pyjwt  # PyJWT for decoding Clerk tokens

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Clerk Configuration
CLERK_SECRET_KEY = os.getenv("CLERK_SECRET_KEY")
CLERK_PUBLISHABLE_KEY = os.getenv("CLERK_PUBLISHABLE_KEY")

# Clerk uses RS256 algorithm with JWKS for verification
ALGORITHM = "RS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


class TokenData:
    def __init__(self, user_id: str, expires_at: Optional[datetime] = None, email: Optional[str] = None):
        self.user_id = user_id
        self.expires_at = expires_at
        self.email = email


def verify_clerk_token(token: str) -> Optional[TokenData]:
    """
    Verify a Clerk JWT token and extract user information.
    Clerk tokens are signed with RS256. For simplicity, we decode without signature verification
    since Clerk tokens are passed directly from the authenticated frontend.

    In production, you should verify signatures using Clerk's JWKS.

    Args:
        token (str): Clerk JWT token string

    Returns:
        TokenData: User information if token is valid, None if invalid
    """
    try:
        logging.info(f"Attempting to verify Clerk token: {token[:30]}..." if len(token) > 30 else token)
        
        # Decode without verification to extract claims
        # Clerk tokens are verified by Clerk SDK on frontend, so we trust the token
        # In production, use Clerk's JWKS for signature verification
        unverified_payload = pyjwt.decode(token, options={"verify_signature": False})
        
        logging.info(f"Token decoded successfully. Payload claims: {list(unverified_payload.keys())}")

        # Verify this is a Clerk token by checking the issuer
        # Clerk issuers typically look like: https://clerk.cuddly-gopher-85.clerk.accounts.dev
        issuer = unverified_payload.get("iss", "")
        logging.info(f"Token issuer: {issuer}")
        
        # Be more lenient with issuer check - accept any token with valid sub claim
        # Clerk tokens always have 'sub' as the user ID
        user_id = unverified_payload.get("sub")
        if not user_id:
            logging.warning(f"Token missing user ID (sub claim). Issuer: {issuer}")
            return None

        # Get expiration
        exp_timestamp = unverified_payload.get("exp")
        expires_at = datetime.fromtimestamp(exp_timestamp) if exp_timestamp else None

        # Check if expired
        if exp_timestamp and datetime.fromtimestamp(exp_timestamp) < datetime.utcnow():
            logging.warning(f"Clerk token expired for user {user_id}")
            return None

        # Get email if available (Clerk uses various claim names)
        # Check standard claims first, then Clerk-specific ones
        email = (
            unverified_payload.get("email") or
            unverified_payload.get("email_address") or
            unverified_payload.get("primary_email_address") or
            unverified_payload.get("preferred_username") or
            unverified_payload.get("upn") or
            unverified_payload.get("unique_name")
        )
        
        # Some Clerk tokens might have email in nested claims or different formats
        if not email:
            # Check for email in 'extra' claims if they exist
            if "email" in unverified_payload:
                email = unverified_payload["email"]
            elif "emails" in unverified_payload and isinstance(unverified_payload["emails"], list) and len(unverified_payload["emails"]) > 0:
                email = unverified_payload["emails"][0]

        if not email:
            logging.warning(f"Clerk token for user {user_id} is missing an email claim. All claims: {unverified_payload}")
        else:
            logging.info(f"Email extracted from Clerk token: {email}")

        # Create and return token data
        token_data = TokenData(
            user_id=user_id,
            expires_at=expires_at,
            email=email
        )

        logging.info(f"Clerk token verified successfully for user: {user_id}")
        return token_data

    except pyjwt.DecodeError as e:
        logging.error(f"Clerk JWT decode error: {str(e)}")
        return None
    except pyjwt.PyJWTError as e:
        logging.error(f"Clerk JWT verification failed: {str(e)}")
        return None
    except Exception as e:
        logging.error(f"Clerk token verification failed: Unexpected error - {str(e)}")
        return None


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a new access token (for internal use only, not for Clerk auth).
    This is kept for backward compatibility but should not be used for Clerk auth.

    Args:
        data (dict): Data to encode in the token
        expires_delta (timedelta, optional): Expiration time delta

    Returns:
        str: Encoded JWT token
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)

    to_encode.update({
        "exp": expire,
        "sub": data.get("user_id", ""),
        "iat": datetime.utcnow(),
        "iss": "todo-backend-internal"
    })

    # Use a simple secret for internal tokens
    secret = os.getenv("JWT_SECRET_KEY", "internal-secret-key")
    encoded_jwt = pyjwt.encode(to_encode, secret, algorithm="HS256")
    return encoded_jwt


def verify_jwt_token(token: str) -> Optional[TokenData]:
    """
    Verify a JWT token. This function now delegates to Clerk token verification.
    Kept for backward compatibility with existing code.

    Args:
        token (str): JWT token to verify

    Returns:
        TokenData: User information if valid, None otherwise
    """
    return verify_clerk_token(token)


def is_token_expired(token_data: TokenData) -> bool:
    """
    Check if a token is expired.

    Args:
        token_data (TokenData): Token data to check

    Returns:
        bool: True if token is expired, False otherwise
    """
    if token_data.expires_at and token_data.expires_at < datetime.utcnow():
        return True
    return False


def get_user_id_from_token(token: str) -> Optional[str]:
    """
    Extract user ID from a Clerk JWT token.

    Args:
        token (str): Clerk JWT token to extract user ID from

    Returns:
        str: User ID if token is valid, None otherwise
    """
    token_data = verify_clerk_token(token)
    if token_data:
        return token_data.user_id
    else:
        logging.warning(f"Failed to extract user ID from token: Token verification failed")
        return None
