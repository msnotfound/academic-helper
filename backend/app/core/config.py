"""Application configuration"""
import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Exam Helper API"
    
    # Ollama Settings
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
    OLLAMA_BASE_URL: str = "http://ollama:11434"
    
    # Redis Settings
    REDIS_URL: str = "redis://redis:6379/0"
    
    # Storage Settings
    UPLOAD_DIR: str = "./data/uploads"
    VECTOR_STORE_DIR: str = "./data/vector_store"
    GENERATED_DIR: str = "./data/generated"
    
    # ChromaDB Settings
    CHROMA_COLLECTION_NAME: str = "exam_documents"
    
    # Embedding Model
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # CORS
    BACKEND_CORS_ORIGINS: list = ["http://localhost:5173", "http://frontend:5173"]
    
    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings()

