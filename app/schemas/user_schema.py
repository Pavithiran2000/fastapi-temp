"""User schemas for request/response validation"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class UserBase(BaseModel):
    """Base user schema with common fields."""
    email: EmailStr
    firstname: str = Field(..., min_length=1, max_length=100)
    lastname: str = Field(..., min_length=1, max_length=100)


class UserCreate(UserBase):
    """
    Schema for user registration/signup.
    
    Attributes:
        email: User's email address
        firstname: User's first name
        lastname: User's last name
        password: Plain text password (will be hashed)
    """
    password: str = Field(..., min_length=8, max_length=100)


class UserLogin(BaseModel):
    """
    Schema for user login.
    
    Attributes:
        email: User's email address
        password: Plain text password
    """
    email: EmailStr
    password: str


class UserResponse(UserBase):
    """
    Schema for user response (excludes password).
    
    Attributes:
        id: User's unique identifier
        email: User's email address
        firstname: User's first name
        lastname: User's last name
        created_at: Account creation timestamp
        updated_at: Last update timestamp
    """
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    """
    Schema for token response.
    
    Note: Tokens are set in HTTP-only cookies, but this schema
    can be used for additional metadata if needed.
    """
    message: str = "Authentication successful"
    user: UserResponse
