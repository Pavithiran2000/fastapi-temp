"""Task CRUD routes"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.task_schema import TaskCreate, TaskUpdate, TaskResponse
from app.crud import task_crud
from app.core.security import get_current_user_id

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id)
):
    """
    Create a new task for the authenticated user.
    
    Args:
        task: Task creation data
        db: Database session
        current_user_id: ID of the authenticated user (from JWT token)
        
    Returns:
        Created task information
    """
    db_task = task_crud.create_task(db=db, task=task, user_id=current_user_id)
    return db_task


@router.get("", response_model=List[TaskResponse])
def get_tasks(
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id)
):
    """
    Get all tasks for the authenticated user.
    
    Args:
        db: Database session
        current_user_id: ID of the authenticated user (from JWT token)
        
    Returns:
        List of user's tasks
    """
    tasks = task_crud.get_tasks_by_user(db=db, user_id=current_user_id)
    return tasks


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id)
):
    """
    Update a specific task.
    
    Args:
        task_id: ID of the task to update
        task_update: Fields to update
        db: Database session
        current_user_id: ID of the authenticated user (from JWT token)
        
    Returns:
        Updated task information
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    db_task = task_crud.update_task(
        db=db,
        task_id=task_id,
        user_id=current_user_id,
        task_update=task_update
    )
    
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    return db_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id)
):
    """
    Delete a specific task.
    
    Args:
        task_id: ID of the task to delete
        db: Database session
        current_user_id: ID of the authenticated user (from JWT token)
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    success = task_crud.delete_task(db=db, task_id=task_id, user_id=current_user_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    return None
