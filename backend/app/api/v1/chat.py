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
    except Exception as e:
        logger.exception("Failed to initialize RAGService during WebSocket connection")
        # Inform client but keep the socket open so they can retry if environment changes
        try:
            await websocket.send_json({"type": "error", "message": f"Server initialization error: {str(e)}"})
        except Exception:
            pass

    # Keep the connection alive and handle each incoming message independently.
    try:
        while True:
            try:
                data = await websocket.receive_text()
            except WebSocketDisconnect:
                logger.info("WebSocket disconnected by client")
                break
            except Exception as e:
                logger.exception("Error receiving websocket message")
                # Try to notify client; if that fails, continue waiting for next message
                try:
                    await websocket.send_json({"type": "error", "message": f"Receive error: {str(e)}"})
                except Exception:
                    pass
                continue

            # Parse message safely
            try:
                message_data = json.loads(data)
            except Exception:
                try:
                    await websocket.send_json({"type": "error", "message": "Invalid JSON received"})
                except Exception:
                    pass
                continue

            user_message = message_data.get("message", "")
            conversation_id = message_data.get("conversation_id")

            if not user_message:
                try:
                    await websocket.send_json({"type": "error", "message": "Empty message received"})
                except Exception:
                    pass
                continue

            # Send acknowledgment (guard sends so exceptions don't tear down connection)
            try:
                await websocket.send_json({"type": "start", "message": "Processing your query..."})
            except Exception:
                # If we can't send, keep processing but don't assume client got the ack
                logger.exception("Failed to send start acknowledgement to client")

            # Stream response from RAG service. Handle errors per-message so socket stays open.
            try:
                async for chunk in rag_service.get_streaming_response(user_message):
                    try:
                        await websocket.send_json({"type": "chunk", "content": chunk})
                    except Exception:
                        # If sending a chunk fails, log and stop streaming for this message
                        logger.exception("Failed to send chunk to websocket client; aborting stream for this message")
                        break

                # Attempt to send completion signal
                try:
                    await websocket.send_json({"type": "end", "message": "Response completed"})
                except Exception:
                    logger.exception("Failed to send end signal to client")

            except Exception as e:
                # Log the error and send a structured error message back to the client.
                logger.exception(f"Error processing message: {str(e)}")
                try:
                    await websocket.send_json({"type": "error", "message": f"Error processing your request: {str(e)}"})
                except Exception:
                    logger.exception("Failed to send error message to websocket client")
                # Don't close the connection; continue to accept further messages.
                continue

    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")
    except Exception as e:
        logger.exception(f"Unexpected WebSocket error: {str(e)}")
        try:
            await websocket.send_json({"type": "error", "message": "Connection error"})
        except Exception:
            pass

