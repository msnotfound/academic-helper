"""RAG (Retrieval Augmented Generation) service"""
from typing import AsyncGenerator, List
import logging
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from app.core.config import settings
import os

# Try optional fallback embeddings
try:
    from langchain.embeddings import HuggingFaceEmbeddings
except Exception:
    HuggingFaceEmbeddings = None

logger = logging.getLogger(__name__)


class RAGService:
    """Service for Retrieval Augmented Generation"""
    
    def __init__(self):
        # Initialize embeddings and vector store with fallbacks
        self.embeddings = None
        self.vector_store = None

        # Try Gemini embeddings first
        if getattr(settings, "USE_NOOP_EMBEDDINGS", False):
            logger.info("USE_NOOP_EMBEDDINGS is set; initializing NoOpStore and skipping external embeddings")
            self._init_noop_store()
        else:
            try:
                self.embeddings = GoogleGenerativeAIEmbeddings(
                    model="models/embedding-001",
                    google_api_key=settings.GOOGLE_API_KEY
                )
                os.makedirs(settings.VECTOR_STORE_DIR, exist_ok=True)
                self.vector_store = Chroma(
                    collection_name=settings.CHROMA_COLLECTION_NAME,
                    embedding_function=self.embeddings,
                    persist_directory=settings.VECTOR_STORE_DIR
                )
                logger.info("Initialized Gemini embeddings and Chroma vector store")
            except Exception:
                logger.exception("Failed to initialize Gemini embeddings; attempting fallback embeddings")
                # Try HuggingFaceEmbeddings fallback
                if HuggingFaceEmbeddings is not None:
                    try:
                        self.embeddings = HuggingFaceEmbeddings()
                        os.makedirs(settings.VECTOR_STORE_DIR, exist_ok=True)
                        self.vector_store = Chroma(
                            collection_name=settings.CHROMA_COLLECTION_NAME,
                            embedding_function=self.embeddings,
                            persist_directory=settings.VECTOR_STORE_DIR
                        )
                        logger.info("Initialized HuggingFaceEmbeddings and Chroma vector store as fallback")
                    except Exception:
                        logger.exception("Failed to initialize HuggingFaceEmbeddings fallback")
                        self._init_noop_store()
                else:
                    logger.warning("HuggingFaceEmbeddings not available in environment; using noop vector store")
                    self._init_noop_store()

        # Initialize Gemini LLM (keep this separate; LLM may still work even if embeddings fail)
        try:
            self.llm = ChatGoogleGenerativeAI(
                model=settings.GEMINI_MODEL,
                google_api_key=settings.GOOGLE_API_KEY,
                temperature=0.7,
                convert_system_message_to_human=True
            )
        except Exception:
            logger.exception("Failed to initialize Gemini LLM; LLN features may be unavailable")
            self.llm = None

    def _init_noop_store(self):
        """Initialize a no-op in-memory vector store that returns empty results.

        This keeps the app functional when embeddings can't be used (e.g., quota/billing issues).
        """
        class NoOpStore:
            def add_texts(self, texts, metadatas=None):
                logger.warning("NoOpStore: add_texts called; ignoring texts")
            def similarity_search(self, query, k=5):
                logger.warning("NoOpStore: similarity_search called; returning empty list")
                return []

        self.vector_store = NoOpStore()
    
    def add_documents(self, texts: List[str], metadatas: List[dict] = None):
        """Add documents to the vector store"""
        try:
            self.vector_store.add_texts(texts=texts, metadatas=metadatas)
            logger.info(f"Added {len(texts)} documents to vector store")
        except Exception as e:
            logger.exception(f"Error adding documents: {str(e)}")
            msg = str(e).lower()
            # If it's a quota/embedding error, switch to NoOpStore to avoid repeated failing calls
            if "quota" in msg or "429" in msg or "embed" in msg:
                logger.warning("Embedding/quota error detected during add_documents; switching to NoOpStore")
                try:
                    self._init_noop_store()
                    logger.info("Switched to NoOpStore; skipping add_texts")
                    return
                except Exception:
                    logger.exception("Failed to initialize NoOpStore after embedding error")
                    raise
            # Otherwise, attempt to reinitialize once and retry
            try:
                logger.info("Attempting to reinitialize embeddings and vector store after add failure")
                self.__init__()
                # Retry once
                self.vector_store.add_texts(texts=texts, metadatas=metadatas)
                logger.info(f"Added {len(texts)} documents to vector store after reinit")
            except Exception:
                logger.exception("Retry to add documents failed; raising")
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
            # results may be docs or plain strings depending on vector store
            contexts = []
            for r in results:
                if hasattr(r, 'page_content'):
                    contexts.append(r.page_content)
                elif isinstance(r, str):
                    contexts.append(r)
                else:
                    # Fallback to str conversion
                    contexts.append(str(r))
            return contexts
        except Exception as e:
            logger.exception(f"Error retrieving context: {str(e)}")
            msg = str(e).lower()
            # If it's an embedding/quota error, switch to NoOpStore and return empty contexts
            if "quota" in msg or "429" in msg or "embed" in msg:
                logger.warning("Embedding/quota error detected during retrieve_context; switching to NoOpStore and returning empty contexts")
                try:
                    self._init_noop_store()
                except Exception:
                    logger.exception("Failed to initialize NoOpStore after retrieval embedding error")
                return []
            # Otherwise, try a single reinit and retry
            try:
                logger.info("Attempting to reinitialize embeddings and vector store after retrieval failure")
                self.__init__()
                results = self.vector_store.similarity_search(query, k=k)
                contexts = [getattr(r, 'page_content', str(r)) for r in results]
                return contexts
            except Exception:
                logger.exception("Reinitialization after retrieval failure also failed; returning empty contexts")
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

