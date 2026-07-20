from fastapi import APIRouter, HTTPException

from app.api.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import chat_service

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post(
    "",
    response_model=ChatResponse,
)
async def chat(request: ChatRequest):

    try:

        response = await chat_service.chat(
            request.message
        )

        return ChatResponse(response=response)

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Unable to generate response.",
        )