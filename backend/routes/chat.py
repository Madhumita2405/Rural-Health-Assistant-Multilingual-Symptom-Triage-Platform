"""
Sehat AI - Chat Routes
Handles free-text health concern submissions with validation.
"""

import logging
from fastapi import APIRouter, HTTPException, status
from schemas.chat import ChatRequest, ChatResponse
from services.chatbot import process_chat_message

router = APIRouter(prefix="/api", tags=["Chat"])
logger = logging.getLogger("rural_health_assistant.routes.chat")

@router.post("/chat", response_model=ChatResponse, status_code=status.HTTP_200_OK)
def chat_endpoint(request: ChatRequest):
    """
    Submits a free-text health concern and returns structured, safe health guidance.
    Accepts user descriptions in their own words.
    """
    try:
        response_data = process_chat_message(
            message=request.message,
            language=request.language
        )
        return ChatResponse(**response_data)
    except Exception as e:
        logger.error("Chat processing failed (%s).", type(e).__name__)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Health guidance is temporarily unavailable. Please try again, and seek urgent care if symptoms may be serious."
        )
