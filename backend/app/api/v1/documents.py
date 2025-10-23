"""Document upload and management endpoints"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.schemas import DocumentUploadResponse
from app.tasks.document_tasks import process_document_task
from app.core.config import settings
import os
import uuid
from datetime import datetime

router = APIRouter()


@router.post("/upload", response_model=DocumentUploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a document (PDF) for processing.
    The document will be OCR'd, chunked, embedded, and stored in the vector database.
    """
    # Validate file type
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    
    # Generate unique document ID
    document_id = str(uuid.uuid4())
    
    # Create upload directory if it doesn't exist
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    
    # Save file
    file_extension = os.path.splitext(file.filename)[1]
    safe_filename = f"{document_id}{file_extension}"
    file_path = os.path.join(settings.UPLOAD_DIR, safe_filename)
    
    # Write file to disk
    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)
    
    # Create background task to process document
    task = process_document_task.delay(document_id, file_path, file.filename)
    
    return DocumentUploadResponse(
        document_id=document_id,
        filename=file.filename,
        task_id=task.id,
        message="Document uploaded successfully. Processing in background."
    )


@router.get("/documents")
async def list_documents():
    """List all uploaded documents"""
    upload_dir = settings.UPLOAD_DIR
    
    if not os.path.exists(upload_dir):
        return {"documents": []}
    
    documents = []
    for filename in os.listdir(upload_dir):
        if filename.endswith('.pdf'):
            file_path = os.path.join(upload_dir, filename)
            stat = os.stat(file_path)
            documents.append({
                "id": os.path.splitext(filename)[0],
                "filename": filename,
                "uploaded_at": datetime.fromtimestamp(stat.st_ctime).isoformat(),
                "size": stat.st_size
            })
    
    return {"documents": documents}


@router.delete("/documents/{document_id}")
async def delete_document(document_id: str):
    """Delete a document"""
    file_path = os.path.join(settings.UPLOAD_DIR, f"{document_id}.pdf")
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Document not found")
    
    os.remove(file_path)
    return {"message": "Document deleted successfully"}

