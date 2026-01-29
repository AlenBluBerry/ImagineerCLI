"""
OpenAI provider implementation.
"""

import os
from typing import Optional
from .base import BaseProvider, GenerationOptions

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


class OpenAIProvider(BaseProvider):
    """OpenAI API provider."""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize OpenAI provider.
        
        Args:
            api_key: Optional API key (defaults to OPENAI_API_KEY env var)
        """
        if api_key is None:
            api_key = os.getenv("OPENAI_API_KEY", "")
        
        super().__init__(api_key)
        
        if OpenAI and self.validate():
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None

    def validate(self) -> bool:
        """Validate OpenAI API key is set."""
        if not OpenAI:
            raise ImportError("openai not installed. Install with: pip install openai")
        return bool(self.api_key)

    def text(self, prompt: str, options: GenerationOptions) -> str:
        """
        Generate text using GPT.
        
        Args:
            prompt: The creative prompt
            options: Generation options
            
        Returns:
            Generated text content
        """
        if not self.client:
            raise RuntimeError("OpenAI provider not properly initialized")

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a creative AI assistant helping designers and artists. Be concise, actionable, and inspiring."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=options.temperature,
                max_tokens=options.max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            raise RuntimeError(f"OpenAI text generation failed: {e}")

    def image(self, prompt: str, options: GenerationOptions) -> str:
        """
        Generate images using DALL-E.
        
        Args:
            prompt: The image generation prompt
            options: Generation options
            
        Returns:
            Image URL
        """
        if not self.client:
            raise RuntimeError("OpenAI provider not properly initialized")

        try:
            response = self.client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                size="1024x1024",
                quality="hd",
                n=1,
            )
            return response.data[0].url
        except Exception as e:
            raise RuntimeError(f"OpenAI image generation failed: {e}")

    def vision(self, input_path: str, prompt: str) -> str:
        """
        Analyze an image using GPT-4 Vision.
        
        Args:
            input_path: Path or URL to the image
            prompt: Analysis prompt
            
        Returns:
            Analysis result
        """
        if not self.client:
            raise RuntimeError("OpenAI provider not properly initialized")

        try:
            with open(input_path, "rb") as image_file:
                image_data = image_file.read()
            
            import base64
            base64_image = base64.b64encode(image_data).decode("utf-8")
            
            response = self.client.chat.completions.create(
                model="gpt-4-vision-preview",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                            }
                        ]
                    }
                ],
                max_tokens=options.max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            raise RuntimeError(f"OpenAI vision analysis failed: {e}")
