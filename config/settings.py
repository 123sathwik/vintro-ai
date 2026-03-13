import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

class Settings:
    PROJECT_NAME: str = "Vintro AI"
    VERSION: str = "1.0.0"
    
    # API Keys
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY")
    LLAMA_API_KEY: str = os.getenv("LLAMA_API_KEY")
    MISTRAL_API_KEY: str = os.getenv("MISTRAL_API_KEY")
    
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./vintro.db")
    
    # System
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"

settings = Settings()
