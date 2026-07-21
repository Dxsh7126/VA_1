from dataclasses import dataclass
from typing import Optional


@dataclass
class TokenUsage:
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


@dataclass
class LLMResponse:
    content: str
    provider: str
    model: str
    usage: Optional[TokenUsage] = None