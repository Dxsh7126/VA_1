import logging

from litellm import acompletion

from app.core.config import settings

logger = logging.getLogger(__name__)


class LLMClient:
    """Wrapper around LiteLLM."""

    def __init__(self):
        self.model = settings.llm_model

    async def generate(self, message: str) -> str:
        """Generate a response from the LLM."""

        logger.info("Sending request to %s", self.model)

        try:
            response = await acompletion(
                model=self.model,
                api_key=settings.groq_api_key,
                messages=[
                    {
                        "role": "user",
                        "content": message,
                    }
                ],
                temperature=settings.temperature,
                max_tokens=settings.max_tokens,
            )

            logger.info("Response received")

            return response.choices[0].message.content
        
        except Exception as e:
            logger.error(str(e))
            return f"Error {e}"


llm_client = LLMClient()