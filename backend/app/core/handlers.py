import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exceptions import VoiceAssistantError

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(VoiceAssistantError)
    async def voice_exception_handler(
        request: Request,
        exc: VoiceAssistantError,
    ):
        logger.exception(exc)

        return JSONResponse(
            status_code=500,
            content={
                "detail": str(exc),
            },
        )