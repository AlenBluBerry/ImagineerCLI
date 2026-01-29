"""
Google Gemini provider implementation.
"""

import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)

import os
from typing import Optional
from .base import BaseProvider, GenerationOptions

from google import genai


class GeminiProvider(BaseProvider):
    """Google Gemini API provider."""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Gemini provider.
        
        Args:
            api_key: Optional API key (defaults to GEMINI_API_KEY env var)
        """
        if api_key is None:
            api_key = os.getenv("GEMINI_API_KEY", "")
        
        super().__init__(api_key)
        
        if genai and self.validate():
            self.client = genai.Client(api_key=self.api_key)
            self.model = self.client
            self.vision_model = self.client
        else:
            self.model = None
            self.vision_model = None

    def validate(self) -> bool:
        """Validate Gemini API key is set."""
        if not genai:
            raise ImportError("google-generativeai not installed. Install with: pip install google-generativeai")
        return bool(self.api_key)

    def text(self, prompt: str, options: GenerationOptions) -> str:
        """
        Generate text using Gemini.
        
        Args:
            prompt: The creative prompt
            options: Generation options
            
        Returns:
            Generated text content
        """
        if not self.model:
            raise RuntimeError("Gemini provider not properly initialized")

        try:
            response = self.client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
                config={
                    "temperature": options.temperature,
                    "max_output_tokens": options.max_tokens,
                }
            )
            if response.text is None:
                raise RuntimeError("Gemini returned empty response")
            return response.text
        except Exception as e:
            raise RuntimeError(f"Gemini text generation failed: {e}")

    def image(self, prompt: str, options: GenerationOptions) -> str:
        """
        Generate images using Gemini (via prompt engineering).
        
        Note: Gemini doesn't directly generate images. This prompts
        for detailed image generation instructions.
        
        Args:
            prompt: The image generation prompt
            options: Generation options
            
        Returns:
            Detailed image generation prompt
        """
        if not self.model:
            raise RuntimeError("Gemini provider not properly initialized")

        enhanced_prompt = f"""You are a professional art director and visual designer.
Generate a detailed, high-quality image generation prompt for DALL-E or Stable Diffusion.

The prompt should be specific, evocative, and production-ready.

User request: {prompt}

Generate only the image prompt, nothing else."""

        try:
            response = self.client.models.generate_content(
                model="gemini-2.0-flash",
                contents=enhanced_prompt
            )
            if response.text is None:
                raise RuntimeError("Gemini returned empty response")
            return response.text
        except Exception as e:
            raise RuntimeError(f"Gemini image prompt generation failed: {e}")

    def vision(self, input_path: str, prompt: str) -> str:
        """
        Analyze an image using Gemini Vision.
        
        Args:
            input_path: Path to the image to analyze
            prompt: Analysis prompt
            
        Returns:
            Analysis result
        """
        if not self.vision_model:
            raise RuntimeError("Gemini vision model not properly initialized")

        try:
            from PIL import Image
            image = Image.open(input_path)
            response = self.vision_model.models.generate_content(
                model="gemini-2.0-pro-vision",
                contents=[prompt, image]
            )
            if response.text is None:
                raise RuntimeError("Gemini returned empty response")
            return response.text
        except ImportError:
            raise ImportError("Pillow not installed. Install with: pip install Pillow")
        except Exception as e:
            raise RuntimeError(f"Gemini vision analysis failed: {e}")
