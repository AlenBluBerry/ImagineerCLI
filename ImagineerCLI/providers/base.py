"""
Base provider interface for all AI model providers.

Each provider must implement this interface to work with the CLI.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional, Dict, Any


@dataclass
class GenerationOptions:
    """Options for content generation."""
    
    temperature: float = 0.7
    max_tokens: int = 2048
    style: Optional[str] = None
    reference: Optional[str] = None
    metadata: Dict[str, Any] = None


class BaseProvider(ABC):
    """Abstract base class for all AI providers."""

    def __init__(self, api_key: str):
        """
        Initialize provider with API key.
        
        Args:
            api_key: The API key for this provider
        """
        self.api_key = api_key
        self.name = self.__class__.__name__

    @abstractmethod
    def text(self, prompt: str, options: GenerationOptions) -> str:
        """
        Generate text content.
        
        Args:
            prompt: The creative prompt
            options: Generation options
            
        Returns:
            Generated text content
        """
        pass

    @abstractmethod
    def image(self, prompt: str, options: GenerationOptions) -> str:
        """
        Generate an image.
        
        Args:
            prompt: The image generation prompt
            options: Generation options (includes size, style, etc.)
            
        Returns:
            Image URL or local path
        """
        pass

    @abstractmethod
    def vision(self, input_path: str, prompt: str) -> str:
        """
        Analyze an image with vision capabilities.
        
        Args:
            input_path: Path to the image to analyze
            prompt: Analysis prompt
            
        Returns:
            Analysis result
        """
        pass

    def style(self, prompt: str, reference: Optional[str] = None) -> str:
        """
        Generate style-aware content based on reference.
        
        Args:
            prompt: The prompt to style
            reference: Reference image or style name
            
        Returns:
            Styled output
        """
        options = GenerationOptions(
            style=reference,
            reference=reference
        )
        return self.text(f"Style: {reference}\n\n{prompt}", options)

    def validate(self) -> bool:
        """
        Validate that the provider is properly configured.
        
        Returns:
            True if valid, False otherwise
        """
        return bool(self.api_key)
