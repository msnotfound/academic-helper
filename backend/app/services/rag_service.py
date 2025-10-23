"""RAG (Retrieval Augmented Generation) service"""
from typing import AsyncGenerator, List
import logging
from langchain_community.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM
from app.core.config import settings
import os

logger = logging.getLogger(__name__)


class RAGService:
    """Service for Retrieval Augmented Generation"""
    
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL
        )
        
        # Initialize ChromaDB
        os.makedirs(settings.VECTOR_STORE_DIR, exist_ok=True)
        self.vector_store = Chroma(
            collection_name=settings.CHROMA_COLLECTION_NAME,
            embedding_function=self.embeddings,
            persist_directory=settings.VECTOR_STORE_DIR
        )
        
        # Initialize Ollama LLM
        self.llm = OllamaLLM(
            model=settings.OLLAMA_MODEL,
            base_url=settings.OLLAMA_BASE_URL
        )
    
    def add_documents(self, texts: List[str], metadatas: List[dict] = None):
        """Add documents to the vector store"""
        try:
            self.vector_store.add_texts(
                texts=texts,
                metadatas=metadatas
            )
            logger.info(f"Added {len(texts)} documents to vector store")
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
            raise
    
    def retrieve_context(self, query: str, k: int = 5) -> List[str]:
        """
        Retrieve relevant context for a query.
        
        Args:
            query: The user's query
            k: Number of documents to retrieve
        
        Returns:
            List of relevant text chunks
        """
        try:
            results = self.vector_store.similarity_search(query, k=k)
            contexts = [doc.page_content for doc in results]
            return contexts
        except Exception as e:
            logger.error(f"Error retrieving context: {str(e)}")
            return []
    
    async def get_streaming_response(self, query: str) -> AsyncGenerator[str, None]:
        """
        Get a streaming response from the LLM with RAG.
        
        Args:
            query: The user's query
        
        Yields:
            Chunks of the response text
        """
        try:
            # Retrieve relevant context
            contexts = self.retrieve_context(query, k=5)
            
            # Build prompt
            if contexts:
                context_text = "\n\n".join(contexts)
                prompt = f"""You are a helpful academic assistant. Use the following context to answer the user's question. If the context doesn't contain relevant information, you can use your general knowledge, but mention that you're doing so.

Context:
{context_text}

Question: {query}

Answer:"""
            else:
                prompt = f"""You are a helpful academic assistant. Answer the following question to the best of your ability.

Question: {query}

Answer:"""
            
            # Stream response from LLM
            response = self.llm.invoke(prompt)
            
            # Simulate streaming by chunking the response
            # In a real implementation, we'd use the streaming API
            chunk_size = 20
            for i in range(0, len(response), chunk_size):
                chunk = response[i:i + chunk_size]
                yield chunk
        
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            yield f"Error: {str(e)}"
    
    def get_response(self, query: str) -> str:
        """
        Get a complete response from the LLM with RAG.
        
        Args:
            query: The user's query
        
        Returns:
            The complete response
        """
        try:
            # Retrieve relevant context
            contexts = self.retrieve_context(query, k=5)
            
            # Build prompt
            if contexts:
                context_text = "\n\n".join(contexts)
                prompt = f"""You are a helpful academic assistant. Use the following context to answer the question accurately and concisely.

Context:
{context_text}

Question: {query}

Answer:"""
            else:
                prompt = f"""You are a helpful academic assistant. Answer the following question.

Question: {query}

Answer:"""
            
            # Get response from LLM
            response = self.llm.invoke(prompt)
            return response
        
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return f"Error generating response: {str(e)}"

