"""
Style presets for creative output.

Predefined styles for consistent, professional creative work.
"""

STYLE_PRESETS = {
    "brutalist": {
        "name": "Brutalist",
        "description": "Raw, structural, bold, minimalist",
        "color_palette": ["#000000", "#FFFFFF", "#999999"],
        "typography": "Geometric Sans-Serif (DM Sans, Grotesk)",
        "keywords": ["industrial", "minimal", "structural", "raw", "geometric"],
        "mood": "serious, strong, architectural"
    },
    "glassmorphism": {
        "name": "Glassmorphism",
        "description": "Frosted glass, transparency, soft blur, depth",
        "color_palette": ["#FFFFFF", "#E8E8FF", "#A0A0FF"],
        "typography": "Modern Sans-Serif (Inter, Helvetica Neue)",
        "keywords": ["glass", "frosted", "transparent", "blur", "depth", "layered"],
        "mood": "modern, soft, ethereal"
    },
    "editorial": {
        "name": "Editorial",
        "description": "Magazine-style, typography-first, classic",
        "color_palette": ["#1A1A1A", "#FFFFFF", "#E8E8E8"],
        "typography": "Serif + Sans-Serif (Georgia + Helvetica)",
        "keywords": ["editorial", "magazine", "typography", "classic", "sophisticated"],
        "mood": "sophisticated, editorial, timeless"
    },
    "cyberpunk": {
        "name": "Cyberpunk",
        "description": "Neon, futuristic, high contrast, digital",
        "color_palette": ["#000000", "#00FF00", "#FF00FF", "#00FFFF"],
        "typography": "Bold Tech (Courier, IBM Plex Mono)",
        "keywords": ["neon", "cyber", "digital", "high-tech", "glitch", "futuristic"],
        "mood": "edgy, futuristic, digital, aggressive"
    },
    "minimal-luxury": {
        "name": "Minimal Luxury",
        "description": "Refined, spaced, premium, understated elegance",
        "color_palette": ["#FAFAFA", "#000000", "#D4AF37"],
        "typography": "Premium Serif (Garamond, Bodoni)",
        "keywords": ["luxury", "minimal", "refined", "premium", "elegant", "whitespace"],
        "mood": "luxurious, refined, premium, exclusive"
    },
    "retro": {
        "name": "Retro",
        "description": "Vintage, nostalgic, warm, analog feel",
        "color_palette": ["#D4864C", "#8B4513", "#DAA520", "#CD5C5C"],
        "typography": "Retro (Futura, Copperplate)",
        "keywords": ["retro", "vintage", "nostalgic", "analog", "warm", "70s"],
        "mood": "nostalgic, warm, vintage, playful"
    },
    "futuristic": {
        "name": "Futuristic",
        "description": "Holographic, quantum, forward-thinking, innovative",
        "color_palette": ["#0A0E27", "#00D9FF", "#FF006E", "#8338EC"],
        "typography": "Modern Tech (IBM Plex Sans, Orbitron)",
        "keywords": ["futuristic", "holographic", "quantum", "innovative", "tech"],
        "mood": "innovative, forward-thinking, technological"
    }
}


def get_style(name: str) -> dict:
    """
    Get a style preset by name.
    
    Args:
        name: Style name (e.g., 'brutalist')
        
    Returns:
        Style preset dictionary
    """
    style_name = name.lower().replace(" ", "-")
    if style_name not in STYLE_PRESETS:
        raise ValueError(f"Unknown style: {name}. Available: {', '.join(STYLE_PRESETS.keys())}")
    return STYLE_PRESETS[style_name]


def list_styles() -> dict:
    """
    List all available style presets.
    
    Returns:
        Dictionary of all styles
    """
    return STYLE_PRESETS.copy()


def get_style_description(name: str) -> str:
    """
    Get description and keywords for a style.
    
    Args:
        name: Style name
        
    Returns:
        Formatted style description
    """
    style = get_style(name)
    return f"""
{style['name']}
{style['description']}

Colors: {', '.join(style['color_palette'])}
Typography: {style['typography']}
Mood: {style['mood']}
Keywords: {', '.join(style['keywords'])}
"""
