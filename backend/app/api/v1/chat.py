"""Chat WebSocket endpoint for Mode 1"""
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.rag_service import RAGService
import json
import logging

router = APIRouter()
logger = logging.getLogger(__name__)


@router.websocket("/ws/chat")
async def chat_endpoint(websocket: WebSocket):
    """
    WebSocket endpoint for real-time chat with RAG.
    Streams responses from the LLM back to the client.
    """
    await websocket.accept()
    
    try:
        rag_service = RAGService()
        
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            user_message = message_data.get("message", "")
            conversation_id = message_data.get("conversation_id")
            
            if not user_message:
                await websocket.send_json({
                    "type": "error",
                    "message": "Empty message received"
                })
                continue
            
            # Send acknowledgment
            await websocket.send_json({
                "type": "start",
                "message": "Processing your query..."
            })
            
            try:
                # Stream response from RAG service
                async for chunk in rag_service.get_streaming_response(user_message):
                    await websocket.send_json({
                        "type": "chunk",
                        "content": chunk
                    })
                
                # Send completion signal
                await websocket.send_json({
                    "type": "end",
                    "message": "Response completed"
                })
                
            except Exception as e:
                logger.error(f"Error processing message: {str(e)}")
                await websocket.send_json({
                    "type": "error",
                    "message": f"Error processing your request: {str(e)}"
                })
    
    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")
    except Exception as e:
        logger.error(f"WebSocket error: {str(e)}")
        try:
            await websocket.send_json({
                "type": "error",
                "message": "Connection error"
            })
        except:
            pass

