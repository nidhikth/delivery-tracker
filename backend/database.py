"""
database.py
===========
Database configuration and setup. Manages SQLAlchemy engine, session factory,
and provides database session dependency for API endpoints.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# SQLite database URL for storing order data locally
DATABASE_URL = "sqlite:///./delivery_tracker.db"

# Create database engine with connection settings
# check_same_thread=False allows multiple threads to use the same connection
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Session factory for creating new database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all ORM models
Base = declarative_base()

def get_db():
    """
    Dependency function that provides a database session.
    Used in FastAPI endpoint functions via 'Depends(get_db)'.
    Ensures proper session cleanup after each request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        # Close the session after request is complete
        db.close()