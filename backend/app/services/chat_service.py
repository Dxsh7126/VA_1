import logging

from app.llm.client import llm_client

logger = logging.getLogger(__name__)


class ChatService:
    """Business logic for chat interactions."""

    async def generate_response(self, message: str):
        logger.info("Generating response")

        messages = [
            {
                "role":"user",
                "content":message
             }
        ]
        async for chunk in llm_client.generate(messages):
            yield chunk


chat_service = ChatService()