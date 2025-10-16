"""CRUD operations for User model"""

from sqlalchemy.orm import Session
from typing import Optional

from app.models.user import User
from app.schemas.user_schema import UserCreate
from app.core.security import get_password_hash


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """
    Retrieve a user by email address.
    
    Args:
        db: Database session
        email: User's email address
        
    Returns:
        User object if found, None otherwise
    """
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    """
    Retrieve a user by ID.
    
    Args:
        db: Database session
        user_id: User's unique identifier
        
    Returns:
        User object if found, None otherwise
    """
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user: UserCreate) -> User:
    """
    Create a new user with hashed password.
    
    Args:
        db: Database session
        user: User creation schema with plain password
        
    Returns:
        Newly created User object
    """
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        firstname=user.firstname,
        lastname=user.lastname,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
