"""Database configuration for PostgreSQL with SQLAlchemy"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

# ✅ Updated: Create PostgreSQL database engine
# Format: postgresql://username:password@host/dbname
engine = create_engine(
    settings.database_url,  # Will be your postgresql:// URL from Render
    pool_pre_ping=True,
    pool_size=20,
    max_overflow=30,
    echo=False,
    connect_args={
        "connect_timeout": 10
    }
)

# Create session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# Dependency to get database session
def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Initialize database tables"""
    try:
        # ✅ CRITICAL: SQLAlchemy will automatically create tables in PostgreSQL
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully")
        
        # 🗑️ REMOVED: The MySQL-specific schema update block (lines 46-61)
        # This code used MySQL's information_schema and would fail on PostgreSQL
        
    except Exception as e:
        logger.error(f"Error creating database tables: {e}")
        raise

def drop_db():
    """Drop all database tables (for testing)"""
    try:
        Base.metadata.drop_all(bind=engine)
        logger.info("Database tables dropped successfully")
    except Exception as e:
        logger.error(f"Error dropping database tables: {e}")
        raise