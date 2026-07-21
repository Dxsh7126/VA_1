import logging
from litellm import acompletion

from app.core.config import settings
from app.core.exceptions import LLMError
from app.llm.models import LLMResponse, TokenUsage

logger = logging.getLogger(__name__)

usage= None

class LLMClient:
    """Wrapper around LiteLLM."""

    def __init__(self):
        self.model = settings.llm_model

    async def generate(self, messages):
        """Generate a response from the LLM."""

        logger.info("Sending request to %s", self.model)

        try:
            response = await acompletion(
                model=self.model,
                api_key=settings.groq_api_key,
                messages=messages,
                temperature=settings.temperature,
                max_tokens=settings.max_tokens,
            )

            logger.info("Response received")

            if getattr(response, "usage",None):
                usage = TokenUsage(
                    prompt_tokens=response.usage.prompt_tokens,
                    completion_tokens=response.usage.completion_tokens,
                    total_tokens=response.usage.total_tokens
                )
            return LLMResponse(
                content=response.choices[0].message.content,
                provider=settings.llm_provider,
                model=self.model,
                usage=usage,
            )
        
        except Exception as e:
            raise LLMError(
                "Failed to generate AI Response"
            )


llm_client = LLMClient()