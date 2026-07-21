class VoiceAssistantError(Exception):
    """Base application exception."""


class LLMError(VoiceAssistantError):
    """Raised when the LLM request fails."""


class ConfigurationError(VoiceAssistantError):
    """Raised when configuration is invalid."""