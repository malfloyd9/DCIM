"""
Local SQLite database connection for DCIM Build.
"""
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# DB file next to this package (backend/dcim.db when run from project root)
DB_DIR = Path(__file__).resolve().parent
SQLITE_URL = f"sqlite:///{DB_DIR / 'dcim.db'}"

engine = create_engine(
    SQLITE_URL,
    connect_args={"check_same_thread": False},
    echo=False,  # set True for SQL logging
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Dependency: yield a DB session and close it after use."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
