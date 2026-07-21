from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health")
async def health():
    return {   
    "status":"healthy",
    "version":"0.1.0",
    "environment":"development",
    "provider":"groq",
    "model":"openai/gpt-oss-120b"
}