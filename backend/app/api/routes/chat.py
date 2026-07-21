from fastapi import APIRouter, HTTPException

from app.api.schemas.chat import ChatRequest
from app.services.chat_service import chat_service
from app.core.config import settings
from fastapi.responses import StreamingResponse

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("")
async def chat(request: ChatRequest):

    try:
        async def stream():
            async for chunk in chat_service.generate_response(request.message):
                yield chunk.content
            
        return StreamingResponse(
            stream(),
            media_type="text/plain" 
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate response.",
        )