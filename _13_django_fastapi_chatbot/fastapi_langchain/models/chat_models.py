from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ChatRequest(BaseModel):
    """Request model for chat messages"""
    message: str = Field(..., description="User message", min_length=1, max_length=2000)
    session_id: Optional[str] = Field(default="default", description="Session identifier")


class ChatResponse(BaseModel):
    """Response model for chat messages"""
    response: str = Field(..., description="Bot response message")
    session_id: str = Field(..., description="Session identifier")
    timestamp: datetime = Field(default_factory=datetime.now, description="Response timestamp")


class ErrorResponse(BaseModel):
    """Error response model"""
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Detailed error information")


class HealthResponse(BaseModel):
    """Health check response model"""
    status: str = Field(..., description="Service status")
    timestamp: datetime = Field(default_factory=datetime.now, description="Check timestamp") 



class HistoryItem(BaseModel):
    """Single history entry to load into a session"""
    type: str = Field(..., description="Message type: 'human'|'user' or 'ai'|'assistant'")
    content: str = Field(..., description="Message content")


class SetHistoryRequest(BaseModel):
    """Request model to set a list of messages into a session history"""
    session_id: Optional[str] = Field(default="default", description="Session identifier")
    history: list[HistoryItem] = Field(default_factory=list, description="Ordered list of messages to set for the session") 