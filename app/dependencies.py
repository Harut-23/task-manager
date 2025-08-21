from app.database import get_db
from app.config import settings
from sqlalchemy.orm import Session

def get_database() -> Session:
    """Get database session."""
    return get_db()

def get_settings():
    """Get application settings."""
    return settings