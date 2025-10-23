"""Job management endpoints for Mode 2"""
from fastapi import APIRouter, HTTPException
from app.models.schemas import GenerateAnswersRequest, JobStatus, GeneratedDocument
from app.tasks.generation_tasks import generate_answers_task
from app.worker import celery_app
from app.core.config import settings
from datetime import datetime
import os

router = APIRouter()


@router.post("/generate-answers")
async def generate_answers(request: GenerateAnswersRequest):
    """
    Start a background job to generate answers for an assignment.
    Returns a job ID that can be used to track progress.
    """
    # Verify the assignment file exists
    file_path = os.path.join(settings.UPLOAD_DIR, f"{request.assignment_file_id}.pdf")
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Assignment file not found")
    
    # Create background task
    task = generate_answers_task.delay(
        assignment_file_id=request.assignment_file_id,
        use_handwriting=request.use_handwriting,
        tone=request.tone
    )
    
    return {
        "job_id": task.id,
        "message": "Answer generation started",
        "status": "pending"
    }


@router.get("/jobs/{job_id}/status", response_model=JobStatus)
async def get_job_status(job_id: str):
    """
    Get the status of a background job.
    """
    task = celery_app.AsyncResult(job_id)
    
    if task.state == "PENDING":
        response = JobStatus(
            job_id=job_id,
            status="pending",
            progress=0.0,
            message="Task is waiting to be processed",
            result=None,
            error=None,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
    elif task.state == "STARTED" or task.state == "PROGRESS":
        info = task.info or {}
        response = JobStatus(
            job_id=job_id,
            status="processing",
            progress=info.get("progress", 0.0),
            message=info.get("message", "Processing..."),
            result=None,
            error=None,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
    elif task.state == "SUCCESS":
        result = task.result or {}
        response = JobStatus(
            job_id=job_id,
            status="completed",
            progress=100.0,
            message="Task completed successfully",
            result=result,
            error=None,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
    elif task.state == "FAILURE":
        response = JobStatus(
            job_id=job_id,
            status="failed",
            progress=0.0,
            message="Task failed",
            result=None,
            error=str(task.info),
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
    else:
        response = JobStatus(
            job_id=job_id,
            status=task.state.lower(),
            progress=0.0,
            message=f"Task state: {task.state}",
            result=None,
            error=None,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
    
    return response


@router.get("/generated-documents")
async def list_generated_documents():
    """List all generated documents"""
    generated_dir = settings.GENERATED_DIR
    
    if not os.path.exists(generated_dir):
        return {"documents": []}
    
    documents = []
    for filename in os.listdir(generated_dir):
        if filename.endswith('.pdf'):
            file_path = os.path.join(generated_dir, filename)
            stat = os.stat(file_path)
            documents.append({
                "id": os.path.splitext(filename)[0],
                "filename": filename,
                "created_at": datetime.fromtimestamp(stat.st_ctime).isoformat(),
                "file_path": file_path
            })
    
    return {"documents": documents}

