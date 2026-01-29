"""
Prompt engineering and enhancement utilities.

Tools for making prompts better, more specific, and more actionable.
"""

from typing import Optional, List
from enum import Enum


class CreativeRole(Enum):
    """Creative roles for context-aware prompting."""
    
    UI_DESIGNER = "UI Designer"
    GRAPHIC_DESIGNER = "Graphic Designer"
    ARTIST = "Artist"
    FASHION_DESIGNER = "Fashion Designer"
    MOTION_DESIGNER = "Motion Designer"
    CREATIVE_DEVELOPER = "Creative Developer"


class StylePreset(Enum):
    """Visual style presets."""
    
    BRUTALIST = "Brutalist"
    GLASSMORPHISM = "Glassmorphism"
    EDITORIAL = "Editorial"
    CYBERPUNK = "Cyberpunk"
    MINIMAL_LUXURY = "Minimal Luxury"
    RETRO = "Retro"
    FUTURISTIC = "Futuristic"


class PromptEngine:
    """Advanced prompt engineering for creative tasks."""

    @staticmethod
    def enhance_text_prompt(
        prompt: str,
        role: Optional[str] = None,
        style: Optional[str] = None,
        context: Optional[str] = None
    ) -> str:
        """
        Enhance a text prompt with context and style.
        
        Args:
            prompt: The base prompt
            role: Creative role for context
            style: Visual style preset
            context: Additional context
            
        Returns:
            Enhanced prompt
        """
        parts = []
        
        if role:
            parts.append(f"As a {role}:")
        
        parts.append(prompt)
        
        if style:
            parts.append(f"\nStyle: {style}")
        
        if context:
            parts.append(f"\nContext: {context}")
        
        return "\n".join(parts)

    @staticmethod
    def enhance_image_prompt(
        description: str,
        style: Optional[str] = None,
        mood: Optional[str] = None,
        quality: Optional[str] = None,
        details: Optional[List[str]] = None
    ) -> str:
        """
        Create a detailed image generation prompt.
        
        Args:
            description: Main subject/description
            style: Visual style
            mood: Emotional mood/atmosphere
            quality: Quality/detail level
            details: Additional detail points
            
        Returns:
            Complete image prompt
        """
        parts = [description]
        
        if style:
            parts.append(f"Style: {style}")
        
        if mood:
            parts.append(f"Mood: {mood}")
        
        if quality:
            parts.append(f"Quality: {quality}")
        
        if details:
            parts.append("Details: " + ", ".join(details))
        
        # Add professional quality hints
        parts.append("Professional, high-quality, detailed")
        
        return ", ".join(parts)

    @staticmethod
    def remix_prompt(original: str, modification: str) -> str:
        """
        Create a variation of a prompt.
        
        Args:
            original: Original prompt
            modification: Modification request
            
        Returns:
            Remixed prompt
        """
        return f"{original}\n\nVariation: {modification}"

    @staticmethod
    def style_transfer_prompt(
        concept: str,
        reference_style: str
    ) -> str:
        """
        Create a style transfer prompt.
        
        Args:
            concept: The concept to style
            reference_style: Reference style or image
            
        Returns:
            Style transfer prompt
        """
        return f"Reinterpret '{concept}' in the style of {reference_style}"

    @staticmethod
    def moodboard_prompt(
        theme: str,
        aesthetics: List[str],
        mood: Optional[str] = None
    ) -> str:
        """
        Create a moodboard generation prompt.
        
        Args:
            theme: Moodboard theme
            aesthetics: List of aesthetic elements
            mood: Overall mood
            
        Returns:
            Moodboard prompt
        """
        aesthetics_str = ", ".join(aesthetics)
        
        prompt = f"""Create a mood board concept for: {theme}

Aesthetics: {aesthetics_str}"""
        
        if mood:
            prompt += f"\nOverall Mood: {mood}"
        
        return prompt

    @staticmethod
    def brief_to_prompt(
        brief: str,
        deliverable: str,
        constraints: Optional[List[str]] = None
    ) -> str:
        """
        Convert a creative brief to a structured prompt.
        
        Args:
            brief: The creative brief
            deliverable: What to deliver (poster, UI, etc.)
            constraints: List of constraints
            
        Returns:
            Structured prompt
        """
        prompt = f"""Creative Brief:
{brief}

Deliverable: {deliverable}"""
        
        if constraints:
            prompt += f"\n\nConstraints:\n" + "\n".join(f"• {c}" for c in constraints)
        
        return prompt

    @staticmethod
    def analyze_prompt(prompt: str) -> dict:
        """
        Analyze a prompt for completeness.
        
        Args:
            prompt: The prompt to analyze
            
        Returns:
            Analysis dictionary
        """
        analysis = {
            "length": len(prompt),
            "has_style": any(style.value.lower() in prompt.lower() for style in StylePreset),
            "has_emotion": any(word in prompt.lower() for word in ["mood", "feel", "vibe", "emotion"]),
            "has_constraints": any(word in prompt.lower() for word in ["size", "color", "aspect", "ratio"]),
            "is_detailed": len(prompt.split()) > 15,
        }
        return analysis
