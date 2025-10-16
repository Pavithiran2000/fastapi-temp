"""Task database model"""

from sqlalchemy import Column, String, Text, Boolean, Integer, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base, BaseModel


class Task(Base, BaseModel):
    """
    Task model for managing user tasks.
    
    Attributes:
        title: Task title
        description: Detailed task description
        completed: Task completion status
        user_id: Foreign key to the user who owns this task
        owner: Relationship to the User model
    """
    
    __tablename__ = "tasks"
    
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    completed = Column(Boolean, default=False, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Relationship
    owner = relationship("User", back_populates="tasks")
    
    def __repr__(self):
        return f"<Task(id={self.id}, title={self.title}, completed={self.completed})>"
