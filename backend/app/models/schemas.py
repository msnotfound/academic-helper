"""API request and response schemas"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class DocumentUploadResponse(BaseModel):
    """Response for document upload"""
    document_id: str
    filename: str
    task_id: str
    message: str


class ChatMessage(BaseModel):
    """Chat message model"""
    role: str  # "user" or "assistant"
    content: str
    timestamp: Optional[datetime] = None


class ChatRequest(BaseModel):
    """Chat request model"""
    message: str
    conversation_id: Optional[str] = None


class GenerateAnswersRequest(BaseModel):
    """Request to generate answers for an assignment"""
    assignment_file_id: str
    use_handwriting: bool = False
    tone: str = "academic"  # academic, casual, concise


class JobStatus(BaseModel):
    """Job status response"""
    job_id: str
    status: str  # pending, processing, completed, failed
    progress: Optional[float] = None
    message: Optional[str] = None
    result: Optional[dict] = None
    error: Optional[str] = None
    created_at: datetime
    updated_at: datetime


class GeneratedDocument(BaseModel):
    """Generated document metadata"""
    id: str
    filename: str
    created_at: datetime
    file_path: str

