import logging
from config.database import engine, Base

def initialize_database():
    """
    Initializes the database by creating all tables defined in the models.
    """
    logging.info("Initializing database and creating tables...")
    try:
        # Import all models here so they are registered with Base.metadata
        # For now, we don't have models yet, but this is where they'd go.
        # from models import user, evaluation, etc.
        
        Base.metadata.create_all(bind=engine)
        logging.info("Database initialized successfully.")
    except Exception as e:
        logging.error(f"Error initializing database: {e}")
        raise

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    initialize_database()
