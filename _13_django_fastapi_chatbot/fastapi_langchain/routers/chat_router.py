from fastapi import APIRouter, HTTPException, Depends
from models.chat_models import ChatRequest, ChatResponse, ErrorResponse, SetHistoryRequest
from services.langchain_service import chat_service
import logging
from typing import List

# Set up logging
logger = logging.getLogger(__name__)

# Create router
router = APIRouter()

@router.post("/", response_model=ChatResponse)
async def send_message(chat_request: ChatRequest):
    """Send a message to the chatbot and get a response"""
    try:
        logger.info(f"Received chat request for session {chat_request.session_id}")
        
        # Get response from LangChain service
        response = await chat_service.get_chat_response(
            message=chat_request.message,
            session_id=chat_request.session_id
        )
        
        return ChatResponse(
            response=response,
            session_id=chat_request.session_id
        )
        
    except Exception as e:
        logger.error(f"Error processing chat request: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process chat request: {str(e)}"
        )

@router.get("/history/{session_id}")
async def get_chat_history(session_id: str):
    """Get chat history for a specific session"""
    try:
        history = chat_service.get_chat_history_for_display(session_id)
        return {"session_id": session_id, "history": history}
        
    except Exception as e:
        logger.error(f"Error getting chat history: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get chat history: {str(e)}"
        )

@router.delete("/session/{session_id}")
async def clear_session(session_id: str):
    """Clear conversation history for a specific session"""
    try:
        success = chat_service.clear_session_memory(session_id)
        if success:
            return {"message": f"Session {session_id} cleared successfully"}
        else:
            return {"message": f"Session {session_id} not found or already empty"}
            
    except Exception as e:
        logger.error(f"Error clearing session: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to clear session: {str(e)}"
        )

@router.get("/sessions")
async def list_active_sessions():
    """List all active chat sessions"""
    try:
        sessions = chat_service.get_active_sessions()
        return {"active_sessions": sessions, "count": len(sessions)}
        
    except Exception as e:
        logger.error(f"Error listing sessions: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to list sessions: {str(e)}"
        )

@router.get("/test")
async def test_endpoint():
    """Test endpoint to verify the chat router is working"""
    return {
        "message": "Chat router is working!",
        "service_status": "active"
    } 


# Endpoint to set history into a session
@router.post("/history/set")
async def set_history(request: SetHistoryRequest):
    try:
        session_id = request.session_id or "default"
        print(f'{session_id=}, {request.history=}')
        loaded = chat_service.set_history(session_id=session_id, items=[{"type": item.type, "content": item.content} for item in request.history])
        return {"message": "History set", "session_id": session_id, "loaded": loaded}
    except Exception as e:
        logger.error(f"Error setting history: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to set history: {str(e)}") 