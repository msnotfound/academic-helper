"""Celery tasks for document processing"""
from app.worker import celery_app
from app.services.document_processor import DocumentProcessor
from app.services.rag_service import RAGService
import logging

logger = logging.getLogger(__name__)


@celery_app.task(bind=True)
def process_document_task(self, document_id: str, file_path: str, filename: str):
    """
    Background task to process a document:
    1. Extract text (with OCR if needed)
    2. Chunk the text
    3. Generate embeddings
    4. Store in vector database
    """
    try:
        logger.info(f"Processing document: {filename} (ID: {document_id})")
        
        # Update task state
        self.update_state(
            state='PROGRESS',
            meta={'progress': 10, 'message': 'Extracting text from document...'}
        )
        
        # Initialize services
        processor = DocumentProcessor()
        rag_service = RAGService()
        
        # Process PDF with LangChain's loader and semantic chunking
        self.update_state(
            state='PROGRESS',
            meta={'progress': 30, 'message': 'Processing PDF with semantic chunking...'}
        )
        
        chunks, chunk_metadatas = processor.process_pdf_with_langchain(file_path)
        logger.info(f"Created {len(chunks)} semantic chunks from {filename}")
        
        # Update task state
        self.update_state(
            state='PROGRESS',
            meta={'progress': 60, 'message': 'Generating embeddings...'}
        )
        
        # Enrich metadata with document info
        for i, metadata in enumerate(chunk_metadatas):
            metadata.update({
                "document_id": document_id,
                "filename": filename,
                "chunk_index": i
            })
        
        # Add to vector store
        rag_service.add_documents(chunks, chunk_metadatas)
        
        # Update task state
        self.update_state(
            state='PROGRESS',
            meta={'progress': 100, 'message': 'Document processed successfully'}
        )
        
        return {
            'document_id': document_id,
            'filename': filename,
            'num_chunks': len(chunks),
            'status': 'completed'
        }
    
    except Exception as e:
        logger.error(f"Error processing document: {str(e)}")
        raise

