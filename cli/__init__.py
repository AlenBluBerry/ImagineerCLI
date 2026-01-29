"""
CLI package initialization.
"""

import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)

from .providers import BaseProvider, GenerationOptions, get_provider
from .commands import create_command, config_command, models_command
from .utils import (
    get_security_manager, splash, console, Colors,
    PromptEngine, StylePreset, CreativeRole
)
from .styles import get_style, list_styles

__version__ = "0.1.0"
__author__ = "Creative AI Team"

__all__ = [
    "BaseProvider",
    "GenerationOptions",
    "get_provider",
    "create_command",
    "config_command",
    "models_command",
    "get_security_manager",
    "splash",
    "console",
    "Colors",
    "PromptEngine",
    "StylePreset",
    "CreativeRole",
    "get_style",
    "list_styles",
]
