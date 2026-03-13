from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config.settings import settings

Base = declarative_base()

# Create SQLAlchemy engine
engine = create_engine(
    settings.DATABASE_URL,
    # context_args for sqlite to allow multiple threads
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db_session():
    """
    Dependency to get database session.
    """
    session = SessionLocal()
    try:
        return session
    finally:
        session.close()
