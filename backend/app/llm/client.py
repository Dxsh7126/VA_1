import logging
from litellm import acompletion
from typing import AsyncGenerator
from app.core.config import settings
from app.core.exceptions import LLMError
from app.llm.models import LLMResponse, TokenUsage

logger = logging.getLogger(__name__)

class LLMClient:
    """Wrapper around LiteLLM."""

    def __init__(self):
        self.model = settings.llm_model

    async def generate(self, messages: list) -> AsyncGenerator[LLMResponse,None]:
        """Generate a response from the LLM."""

        logger.info("Sending streaming request to %s", self.model)

        try:
            response = await acompletion(
                model=self.model,
                api_key=settings.groq_api_key,
                messages=messages,
                temperature=settings.temperature,
                max_tokens=settings.max_tokens,
                stream=True
            )

            logger.info("Stream connection established")

            async for chunk in response:
                content = chunk.choices[0].delta.content if chunk.choices else None

                if content:
                    yield LLMResponse(
                        content=content,
                        provider=settings.llm_provider,
                        model=self.model,
                        usage=None
                    )
        
        except Exception as e:
            raise LLMError(f"Failed to generate AI Response: {e}")


llm_client = LLMClient()