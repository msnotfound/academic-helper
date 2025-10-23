"""Document processing service - OCR, chunking, embedding"""
import os
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
from typing import List, Dict, Tuple
import logging
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.core.config import settings

logger = logging.getLogger(__name__)


class DocumentProcessor:
    """Process documents: OCR, extract text, chunk, and prepare for embedding"""
    
    def __init__(self):
        # Initialize recursive text splitter for chunking
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """
        Extract text from PDF using PyMuPDF.
        Falls back to OCR if text extraction fails.
        """
        try:
            doc = fitz.open(pdf_path)
            text_content = []
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                text = page.get_text()
                
                # If no text found, use OCR
                if not text.strip():
                    logger.info(f"No text found on page {page_num}, using OCR")
                    text = self._ocr_page(page)
                
                text_content.append(text)
            
            doc.close()
            return "\n\n".join(text_content)
        
        except Exception as e:
            logger.error(f"Error extracting text from PDF: {str(e)}")
            raise
    
    def _ocr_page(self, page) -> str:
        """Perform OCR on a PDF page"""
        try:
            # Render page to image
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # 2x zoom for better OCR
            img_data = pix.tobytes("png")
            
            # Convert to PIL Image
            image = Image.open(io.BytesIO(img_data))
            
            # Perform OCR
            text = pytesseract.image_to_string(image)
            return text
        
        except Exception as e:
            logger.error(f"OCR error: {str(e)}")
            return ""
    
    def process_pdf_with_langchain(self, pdf_path: str) -> Tuple[List[str], List[Dict]]:
        """
        Process PDF using LangChain's loader and semantic chunking.
        
        Args:
            pdf_path: Path to the PDF file
        
        Returns:
            Tuple of (chunks, metadatas) where chunks are text strings and metadatas are dicts
        """
        try:
            logger.info(f"Processing PDF with LangChain loader: {pdf_path}")
            
            # Load PDF using LangChain
            loader = PyMuPDFLoader(pdf_path)
            documents = loader.load()
            
            logger.info(f"Loaded {len(documents)} pages from PDF")
            
            # Split documents into chunks
            chunks = self.text_splitter.split_documents(documents)
            logger.info(f"Text chunking created {len(chunks)} chunks")
            
            # Extract text and metadata
            chunk_texts = [chunk.page_content for chunk in chunks]
            chunk_metadatas = [chunk.metadata for chunk in chunks]
            
            return chunk_texts, chunk_metadatas
        
        except Exception as e:
            logger.error(f"Error processing PDF with LangChain: {str(e)}")
            # Fallback to old method
            logger.info("Falling back to legacy processing method")
            text = self.extract_text_from_pdf(pdf_path)
            chunks = self.chunk_text(text)
            metadatas = [{"source": pdf_path} for _ in chunks]
            return chunks, metadatas
    
    def chunk_text(self, text: str) -> List[str]:
        """
        Split text into chunks using recursive character text splitter.
        
        Args:
            text: The text to chunk
        
        Returns:
            List of text chunks
        """
        chunks = self.text_splitter.split_text(text)
        logger.info(f"Text chunking created {len(chunks)} chunks")
        return chunks
    
    def extract_metadata(self, pdf_path: str) -> Dict:
        """Extract metadata from PDF"""
        try:
            doc = fitz.open(pdf_path)
            metadata = doc.metadata
            
            return {
                "title": metadata.get("title", ""),
                "author": metadata.get("author", ""),
                "subject": metadata.get("subject", ""),
                "num_pages": len(doc)
            }
        except Exception as e:
            logger.error(f"Error extracting metadata: {str(e)}")
            return {}

