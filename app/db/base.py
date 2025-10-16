"""SQLAlchemy base model and common database utilities"""

from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, DateTime
from datetime import datetime, timezone


Base = declarative_base()


def get_utc_now():
    """Get current UTC time"""
    return datetime.now(timezone.utc)


class BaseModel:
    """
    Base model class that includes common fields for all models.
    
    Attributes:
        id: Primary key
        created_at: Timestamp when the record was created
        updated_at: Timestamp when the record was last updated
    """
    
    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), default=get_utc_now, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=get_utc_now, onupdate=get_utc_now, nullable=False)
