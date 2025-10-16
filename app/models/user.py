"""User database model"""

from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from app.db.base import Base, BaseModel


class User(Base, BaseModel):
    """
    User model for authentication and user management.
    
    Attributes:
        firstname: User's first name
        lastname: User's last name
        email: Unique email address for authentication
        hashed_password: Bcrypt hashed password
        tasks: Relationship to user's tasks
    """
    
    __tablename__ = "users"
    
    firstname = Column(String(100), nullable=False)
    lastname = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    
    # Relationship
    tasks = relationship("Task", back_populates="owner", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User(id={self.id}, email={self.email})>"
