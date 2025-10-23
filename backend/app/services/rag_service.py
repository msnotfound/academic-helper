"""RAG (Retrieval Augmented Generation) service"""
from typing import AsyncGenerator, List
import logging
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from app.core.config import settings
import os

logger = logging.getLogger(__name__)


class RAGService:
    """Service for Retrieval Augmented Generation"""
    
    def __init__(self):
        # Initialize Gemini embeddings
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=settings.GOOGLE_API_KEY
        )
        
        # Initialize ChromaDB
        os.makedirs(settings.VECTOR_STORE_DIR, exist_ok=True)
        self.vector_store = Chroma(
            collection_name=settings.CHROMA_COLLECTION_NAME,
            embedding_function=self.embeddings,
            persist_directory=settings.VECTOR_STORE_DIR
        )
        
        # Initialize Gemini LLM
        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.7,
            convert_system_message_to_human=True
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
            
            # Stream response from Gemini
            async for chunk in self.llm.astream(prompt):
                if hasattr(chunk, 'content'):
                    yield chunk.content
                else:
                    yield str(chunk)
        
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
            
            # Get response from Gemini
            response = self.llm.invoke(prompt)
            # Extract content from response
            if hasattr(response, 'content'):
                return response.content
            return str(response)
        
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return f"Error generating response: {str(e)}"

