import logging

from app.llm.client import llm_client

logger = logging.getLogger(__name__)


class ChatService:
    """Business logic for chat interactions."""

    async def generate_re(self, message: str) -> str:
        logger.info("Generating response")

        return await llm_client.generate(message)


chat_service = ChatService()