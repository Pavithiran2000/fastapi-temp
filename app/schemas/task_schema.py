"""Task schemas for request/response validation"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class TaskBase(BaseModel):
    """Base task schema with common fields."""
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    completed: bool = False


class TaskCreate(TaskBase):
    """
    Schema for creating a new task.
    
    Attributes:
        title: Task title
        description: Optional task description
        completed: Task completion status (defaults to False)
    """
    pass


class TaskUpdate(BaseModel):
    """
    Schema for updating a task. All fields are optional.
    
    Attributes:
        title: Optional new title
        description: Optional new description
        completed: Optional new completion status
    """
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    completed: Optional[bool] = None


class TaskResponse(TaskBase):
    """
    Schema for task response.
    
    Attributes:
        id: Task's unique identifier
        title: Task title
        description: Task description
        completed: Task completion status
        user_id: ID of the user who owns this task
        created_at: Task creation timestamp
        updated_at: Last update timestamp
    """
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
