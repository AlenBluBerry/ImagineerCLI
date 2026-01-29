"""
Create command for generating creative assets.

Main command for all creative generation: images, UI, designs, etc.
"""

import os
from typing import Optional
from pathlib import Path

from ..providers import get_provider, GenerationOptions
from ..styles import get_style
from ..utils import (
    PromptEngine, output_panel, success, error, spinner,
    get_security_manager, styled_output, prompt_input
)


class CreateCommand:
    """Handle asset creation across all creative domains."""

    ASSET_TYPES = {
        "image": "Generate images (posters, thumbnails, graphics)",
        "ui": "Generate UI/UX screens and components",
        "poster": "Create poster designs",
        "comic": "Generate comic panels and storyboards",
        "fashion": "Design fashion concepts",
        "moodboard": "Build visual mood boards",
        "wireframe": "Create layout wireframes",
        "palette": "Generate color palettes",
        "typography": "Design typography pairings",
    }

    def __init__(self):
        """Initialize the create command."""
        self.security = get_security_manager()
        self.prompt_engine = PromptEngine()

    def execute(
        self,
        asset_type: str,
        model: str,
        prompt: str,
        style: Optional[str] = None,
        options: Optional[dict] = None
    ) -> str:
        """
        Execute asset creation.
        
        Args:
            asset_type: Type of asset to create
            model: Model provider (gemini, gpt, sd)
            prompt: Creative prompt
            style: Style preset
            options: Additional options (temperature, tokens, etc.)
            
        Returns:
            Generated content or file path
        """
        options = options or {}
        
        # Validate inputs
        if asset_type not in self.ASSET_TYPES:
            raise ValueError(f"Unknown asset type: {asset_type}. Available: {', '.join(self.ASSET_TYPES.keys())}")
        
        # Get API key from secure storage
        api_key = self.security.get_key(model)
        if not api_key:
            raise RuntimeError(f"No API key configured for {model}. Run 'config set-key {model}' first.")
        
        # Enhance prompt with style and context
        enhanced_prompt = self._enhance_prompt(prompt, asset_type, style)
        
        # Get provider
        provider = get_provider(model, api_key)
        
        # Prepare generation options
        gen_options = GenerationOptions(
            temperature=options.get("temperature", 0.7),
            max_tokens=options.get("max_tokens", 2048),
            style=style,
        )
        
        # Generate based on asset type
        return self._generate(asset_type, provider, enhanced_prompt, gen_options)

    def _enhance_prompt(
        self,
        base_prompt: str,
        asset_type: str,
        style: Optional[str] = None
    ) -> str:
        """
        Enhance the prompt with asset-specific context.
        
        Args:
            base_prompt: User's base prompt
            asset_type: Type of asset
            style: Style preset name
            
        Returns:
            Enhanced prompt
        """
        enhancements = {
            "image": "Create a high-quality, professional image:",
            "ui": "Design a modern, user-friendly UI screen:",
            "poster": "Create a striking, professional poster:",
            "comic": "Design engaging comic panels:",
            "fashion": "Design fashion concepts and silhouettes:",
            "moodboard": "Create a cohesive visual mood board:",
            "wireframe": "Create a clear, well-structured layout:",
            "palette": "Generate a professional color palette:",
            "typography": "Design complementary typography pairings:",
        }
        
        enhanced = enhancements.get(asset_type, "") + "\n" + base_prompt
        
        if style:
            try:
                style_info = get_style(style)
                enhanced += f"\n\nStyle: {style_info['name']}\n"
                enhanced += f"Keywords: {', '.join(style_info['keywords'])}\n"
                enhanced += f"Mood: {style_info['mood']}"
            except ValueError:
                pass
        
        return enhanced

    def _generate(
        self,
        asset_type: str,
        provider,
        prompt: str,
        options: GenerationOptions
    ) -> str:
        """
        Generate content based on asset type.
        
        Args:
            asset_type: Type of asset
            provider: AI provider instance
            prompt: Complete prompt
            options: Generation options
            
        Returns:
            Generated content or path
        """
        if asset_type in ["image", "poster", "comic", "fashion"]:
            return provider.image(prompt, options)
        else:
            return provider.text(prompt, options)


def create_command(
    asset_type: str,
    model: str,
    prompt: str,
    style: Optional[str] = None,
    **kwargs
) -> None:
    """
    CLI entry point for create command.
    
    Args:
        asset_type: Type of asset to create
        model: Model provider
        prompt: Creative prompt
        style: Style preset
        **kwargs: Additional options
    """
    try:
        cmd = CreateCommand()
        
        with spinner(f"Creating {asset_type}..."):
            result = cmd.execute(
                asset_type=asset_type,
                model=model,
                prompt=prompt,
                style=style,
                options=kwargs
            )
        
        # Format output based on asset type
        title = f"{asset_type.title()} Generated"
        output_panel(result, title=title)
        success(f"✨ {asset_type.title()} created successfully!")
        
    except Exception as e:
        error(str(e), title=f"Failed to Create {asset_type.title()}")
