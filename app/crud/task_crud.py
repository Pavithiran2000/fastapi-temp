"""CRUD operations for Task model"""

from sqlalchemy.orm import Session
from typing import List, Optional

from app.models.task import Task
from app.schemas.task_schema import TaskCreate, TaskUpdate


def create_task(db: Session, task: TaskCreate, user_id: int) -> Task:
    """
    Create a new task for a user.
    
    Args:
        db: Database session
        task: Task creation schema
        user_id: ID of the user creating the task
        
    Returns:
        Newly created Task object
    """
    db_task = Task(
        title=task.title,
        description=task.description,
        completed=task.completed,
        user_id=user_id
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def get_tasks_by_user(db: Session, user_id: int) -> List[Task]:
    """
    Retrieve all tasks for a specific user.
    
    Args:
        db: Database session
        user_id: ID of the user
        
    Returns:
        List of Task objects belonging to the user
    """
    return db.query(Task).filter(Task.user_id == user_id).all()


def get_task_by_id(db: Session, task_id: int, user_id: int) -> Optional[Task]:
    """
    Retrieve a specific task by ID for a user.
    
    Args:
        db: Database session
        task_id: ID of the task
        user_id: ID of the user (for authorization)
        
    Returns:
        Task object if found and belongs to user, None otherwise
    """
    return db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id
    ).first()


def update_task(db: Session, task_id: int, user_id: int, task_update: TaskUpdate) -> Optional[Task]:
    """
    Update a task's fields.
    
    Args:
        db: Database session
        task_id: ID of the task to update
        user_id: ID of the user (for authorization)
        task_update: Schema with fields to update
        
    Returns:
        Updated Task object if found, None otherwise
    """
    db_task = get_task_by_id(db, task_id, user_id)
    if not db_task:
        return None
    
    # Update only provided fields
    update_data = task_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    db.commit()
    db.refresh(db_task)
    return db_task


def delete_task(db: Session, task_id: int, user_id: int) -> bool:
    """
    Delete a task.
    
    Args:
        db: Database session
        task_id: ID of the task to delete
        user_id: ID of the user (for authorization)
        
    Returns:
        True if task was deleted, False if not found
    """
    db_task = get_task_by_id(db, task_id, user_id)
    if not db_task:
        return False
    
    db.delete(db_task)
    db.commit()
    return True
