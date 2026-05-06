from .groq import GroqLLM
from .base import BaseLLM
from ..core.config import settings


def create_llm() -> BaseLLM:
    provider = settings.LLM_PROVIDER

    if provider == "groq":
        return GroqLLM(
            api_key=settings.LLM_API_KEY,
            model=settings.LLM_MODEL
        )

    raise ValueError(f"Unsupported LLM provider: {provider}")