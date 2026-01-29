"""
Stability AI provider implementation (Stable Diffusion).
"""

import os
import json
from typing import Optional
from .base import BaseProvider, GenerationOptions

try:
    import requests
except ImportError:
    requests = None


class StabilityProvider(BaseProvider):
    """Stability AI (Stable Diffusion) provider."""

    BASE_URL = "https://api.stability.ai/v1"
    ENGINE_ID = "stable-diffusion-v1-6"

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Stability provider.
        
        Args:
            api_key: Optional API key (defaults to STABILITY_API_KEY env var)
        """
        if api_key is None:
            api_key = os.getenv("STABILITY_API_KEY", "")
        
        super().__init__(api_key)

    def validate(self) -> bool:
        """Validate Stability API key is set."""
        if not requests:
            raise ImportError("requests not installed. Install with: pip install requests")
        return bool(self.api_key)

    def _get_headers(self) -> dict:
        """Get request headers with authentication."""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Accept": "application/json",
        }

    def text(self, prompt: str, options: GenerationOptions) -> str:
        """
        Generate text (not supported by Stability AI directly).
        
        Args:
            prompt: The creative prompt
            options: Generation options
            
        Returns:
            Status message
        """
        raise NotImplementedError("Stability AI does not support text generation. Use Gemini or OpenAI for text.")

    def image(self, prompt: str, options: GenerationOptions) -> str:
        """
        Generate images using Stable Diffusion.
        
        Args:
            prompt: The image generation prompt
            options: Generation options
            
        Returns:
            Image file path or URL
        """
        if not self.validate():
            raise RuntimeError("Stability provider not properly initialized")

        if not requests:
            raise ImportError("requests not installed")

        try:
            url = f"{self.BASE_URL}/generation/{self.ENGINE_ID}/text-to-image"
            
            body = {
                "steps": 30,
                "width": 512,
                "height": 512,
                "seed": 0,
                "cfg_scale": 7.0,
                "samples": 1,
                "text_prompts": [
                    {
                        "text": prompt,
                        "weight": 1.0
                    }
                ],
            }
            
            response = requests.post(
                url,
                headers=self._get_headers(),
                json=body,
            )
            
            if response.status_code != 200:
                raise RuntimeError(f"API returned status code {response.status_code}")
            
            data = response.json()
            if "artifacts" in data and len(data["artifacts"]) > 0:
                return data["artifacts"][0]["base64"]
            else:
                raise RuntimeError("No image generated")
                
        except Exception as e:
            raise RuntimeError(f"Stability image generation failed: {e}")

    def vision(self, input_path: str, prompt: str) -> str:
        """
        Vision not supported by Stability AI.
        
        Args:
            input_path: Path to the image
            prompt: Analysis prompt
            
        Returns:
            Error message
        """
        raise NotImplementedError("Stability AI does not support vision/analysis. Use Gemini or OpenAI for vision tasks.")
