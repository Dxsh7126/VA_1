from fastapi import APIRouter, HTTPException

from app.api.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import chat_service
from app.core.config import settings

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post(
    "",
    response_model=ChatResponse,
)
async def chat(request: ChatRequest):

    try:

        llm_response = await chat_service.chat(
            request.message
        )

        return ChatResponse(
            response=llm_response.content,
            provider=settings.llm_response.provider,
            model=llm_response.model
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Unable to generate response.",
        )