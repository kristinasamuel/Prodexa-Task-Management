from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
from sqlmodel import Session
from .auth import get_current_user, get_user_id_from_header
from .chat_controller import ChatRequest, ChatResponse, process_chat_request
from ..database.database import get_sync_session


router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(
    request: ChatRequest,
    user_id: str = Depends(get_user_id_from_header),
    session: Session = Depends(get_sync_session)
):
    """
    Chat endpoint that processes natural language input and returns AI-generated responses
    """
    response = await process_chat_request(user_id, request, session)
    return response