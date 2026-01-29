"""
Provider system for AI models.

Pluggable architecture for different AI providers.
"""

from .base import BaseProvider, GenerationOptions
from .gemini import GeminiProvider
from .openai import OpenAIProvider
from .stability import StabilityProvider

PROVIDERS = {
    "gemini": GeminiProvider,
    "gpt": OpenAIProvider,
    "sd": StabilityProvider,
    "openai": OpenAIProvider,
    "stability": StabilityProvider,
}


def get_provider(name: str, api_key: str = None) -> BaseProvider:
    """
    Get a provider instance by name.
    
    Args:
        name: Provider name (gemini, gpt, sd, etc.)
        api_key: Optional API key override
        
    Returns:
        Provider instance
    """
    name_lower = name.lower()
    if name_lower not in PROVIDERS:
        raise ValueError(f"Unknown provider: {name}. Available: {', '.join(PROVIDERS.keys())}")
    
    provider_class = PROVIDERS[name_lower]
    return provider_class(api_key)


def list_providers() -> dict:
    """
    List all available providers.
    
    Returns:
        Dict of provider names and classes
    """
    return PROVIDERS.copy()


__all__ = [
    "BaseProvider",
    "GenerationOptions",
    "GeminiProvider",
    "OpenAIProvider",
    "StabilityProvider",
    "get_provider",
    "list_providers",
]
