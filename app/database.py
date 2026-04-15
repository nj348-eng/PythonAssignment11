from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings


def get_engine(database_url: str = settings.DATABASE_URL):
    try:
        # Create an engine instance with echo=True to log SQL queries (useful for learning)
        engine = create_engine(database_url, echo=True)
        return engine
    except SQLAlchemyError as e:
        print(f"Error creating engine: {e}")
        raise


def get_sessionmaker(engine):
    return sessionmaker(
        autocommit=False,  # Disable autocommit to control transactions manually
        autoflush=False,   # Disable autoflush to control when changes are sent to the DB
        bind=engine        # Bind the sessionmaker to the provided engine
    )

# Initialize engine and SessionLocal using the factory functions
engine = get_engine()
SessionLocal = get_sessionmaker(engine)

# Base declarative class that our models will inherit from
Base = declarative_base()

def get_db():
    db = SessionLocal()  # Create a new database session
    try:
        yield db  # Provide the session to the caller
    finally:
        db.close()  # Ensure the session is closed after use
