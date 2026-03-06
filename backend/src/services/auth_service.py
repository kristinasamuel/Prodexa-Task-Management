import logging
from typing import Optional
from datetime import datetime, timedelta
from fastapi import HTTPException, status
from sqlmodel import Session, select

from src.models.user_model import User
from src.utils.jwt_utils import verify_clerk_token, TokenData
from src.database.database import get_sync_session


class AuthService:
    """
    Service class for handling Clerk authentication.
    """

    def __init__(self, session: Session):
        self.session = session

    def validate_token(self, token: str) -> Optional[TokenData]:
        """
        Validate a Clerk JWT token and return the user information if valid.

        Args:
            token (str): Clerk JWT token to validate

        Returns:
            TokenData: User information if token is valid, None otherwise
        """
        token_data = verify_clerk_token(token)
        
        if token_data:
            # Ensure user exists in our database, create if not
            self._ensure_user_exists(token_data.user_id, token_data.email)
            return token_data
        
        logging.warning(f"Token validation failed for token: {token[:20]}..." if len(token) > 20 else token)
        return None

    def _ensure_user_exists(self, user_id: str, email: Optional[str] = None):
        """
        Ensure a Clerk user exists in our database.
        Create a placeholder user if they don't exist.

        Args:
            user_id: Clerk user ID
            email: User email from Clerk (optional)
        """
        try:
            # Check if user already exists by ID (Clerk ID is used as primary ID)
            statement = select(User).where(User.id == user_id)
            existing_user = self.session.exec(statement).first()

            if not existing_user:
                # Create a user record for this Clerk user
                # email field is now nullable, so we only set it if provided
                new_user = User(
                    id=user_id,
                    clerk_id=user_id,
                    email=email,
                    clerk_email=email,
                    password="",  # No password needed for Clerk users
                    name=email.split('@')[0] if email else "Clerk User"
                )
                self.session.add(new_user)
                self.session.commit()
                logging.info(f"Created user record for Clerk user: {user_id} (email: {email})")
            elif email:
                # Update email if it's available and different from what we have
                updated = False
                if existing_user.clerk_email != email:
                    existing_user.clerk_email = email
                    updated = True
                
                # If current email is a Clerk placeholder or NULL, update it with real email
                if not existing_user.email or "@clerk.user" in existing_user.email:
                    if existing_user.email != email:
                        existing_user.email = email
                        updated = True
                
                if updated:
                    self.session.add(existing_user)
                    self.session.commit()
                    logging.info(f"Updated email info for Clerk user: {user_id} to {email}")
        except Exception as e:
            logging.error(f"Error ensuring user exists: {str(e)}")
            self.session.rollback()

    def get_current_user_id(self, token: str) -> Optional[str]:
        """
        Extract the user ID from a Clerk JWT token.

        Args:
            token (str): Clerk JWT token to extract user ID from

        Returns:
            str: User ID if token is valid, None otherwise
        """
        token_data = self.validate_token(token)
        if token_data:
            return token_data.user_id
        else:
            logging.warning(f"Failed to extract user ID from token: Token validation failed")
            return None

    def verify_user_owns_resource(self, token: str, user_id_from_route: str) -> bool:
        """
        Verify that the user identified by the token owns the resource
        identified by the user_id in the route.

        Args:
            token (str): Clerk JWT token containing user information
            user_id_from_route (str): User ID from the route parameter

        Returns:
            bool: True if user owns the resource, False otherwise
        """
        current_user_id = self.get_current_user_id(token)
        if not current_user_id:
            return False

        return current_user_id == user_id_from_route

    @staticmethod
    def validate_user_exists(session: Session, user_id: str) -> bool:
        """
        Validate that a user exists in the database.

        Args:
            session: Database session
            user_id: User ID to validate

        Returns:
            bool: True if user exists, False otherwise
        """
        try:
            statement = select(User).where(User.id == user_id)
            user = session.exec(statement).first()
            return user is not None
        except Exception as e:
            logging.error(f"Error validating user exists: {str(e)}")
            return False

    def validate_and_get_user_id(self, token: str, expected_user_id: str) -> str:
        """
        Validate the token and ensure it matches the expected user ID.

        Args:
            token (str): Clerk JWT token to validate
            expected_user_id (str): Expected user ID that should match the token

        Returns:
            str: User ID if validation passes

        Raises:
            HTTPException: If token is invalid or user ID doesn't match
        """
        token_data = self.validate_token(token)

        if not token_data:
            logging.warning(f"Token validation failed in validate_and_get_user_id: {token[:20]}..." if len(token) > 20 else token)
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if token_data.user_id != expected_user_id:
            logging.warning(f"User ID mismatch in validate_and_get_user_id: Expected {expected_user_id}, got {token_data.user_id}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: User ID mismatch"
            )

        return token_data.user_id


# Standalone function for validating tokens without needing a session
def validate_token_standalone(token: str) -> Optional[TokenData]:
    """
    Validate a Clerk JWT token without requiring a database session.
    Also ensures the user exists in the database, creating if necessary.

    Args:
        token (str): Clerk JWT token to validate

    Returns:
        TokenData: User information if token is valid, None otherwise
    """
    token_data = verify_clerk_token(token)
    
    if not token_data:
        return None
    
    # Ensure user exists in database, create if not
    try:
        from src.database.database import sync_engine
        from src.models.user_model import User
        from sqlmodel import Session, select
        
        with Session(sync_engine) as session:
            statement = select(User).where(User.id == token_data.user_id)
            existing_user = session.exec(statement).first()
            
            if not existing_user:
                # Create a user record for this Clerk user
                # email field is now nullable, so we only set it if provided
                new_user = User(
                    id=token_data.user_id,
                    clerk_id=token_data.user_id,
                    email=token_data.email,
                    clerk_email=token_data.email,
                    password="",  # No password needed for Clerk users
                    name=token_data.email.split('@')[0] if token_data.email else "Clerk User"
                )
                session.add(new_user)
                session.commit()
                logging.info(f"Created user record for Clerk user in validate_token_standalone: {token_data.user_id} (email: {token_data.email})")
            elif token_data.email:
                # Update email info if it's available and better than what we have
                updated = False
                if not existing_user.clerk_id:
                    existing_user.clerk_id = token_data.user_id
                    updated = True
                
                if existing_user.clerk_email != token_data.email:
                    existing_user.clerk_email = token_data.email
                    updated = True
                
                # If current email is a Clerk placeholder or NULL, update it with real email
                if not existing_user.email or "@clerk.user" in existing_user.email:
                    if existing_user.email != token_data.email:
                        existing_user.email = token_data.email
                        updated = True
                
                if updated:
                    session.add(existing_user)
                    session.commit()
                    logging.info(f"Updated email info for existing user {existing_user.id} in validate_token_standalone: {token_data.email}")
    except Exception as e:
        logging.error(f"Error ensuring user exists in validate_token_standalone: {str(e)}")
    
    return token_data



def create_validation_exception(detail: str = "Could not validate credentials"):
    """
    Create an HTTP exception for authentication failures.

    Args:
        detail (str): Detail message for the exception

    Returns:
        HTTPException: HTTP 401 Unauthorized exception
    """
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def create_forbidden_exception(detail: str = "Access forbidden"):
    """
    Create an HTTP exception for authorization failures.

    Args:
        detail (str): Detail message for the exception

    Returns:
        HTTPException: HTTP 403 Forbidden exception
    """
    return HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=detail
    )
