"""Application configuration"""
import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Exam Helper API"
    
    # Gemini Settings
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    
    # Redis Settings
    REDIS_URL: str = "redis://redis:6379/0"
    
    # Storage Settings
    UPLOAD_DIR: str = "./data/uploads"
    VECTOR_STORE_DIR: str = "./data/vector_store"
    GENERATED_DIR: str = "./data/generated"
    
    # ChromaDB Settings
    CHROMA_COLLECTION_NAME: str = "exam_documents"
    # Development helper: when True, do not attempt external embeddings (Gemini) and use noop store
    USE_NOOP_EMBEDDINGS: bool = False
    
    # CORS
    BACKEND_CORS_ORIGINS: list = ["http://localhost:5173", "http://frontend:5173"]
    
    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings()

