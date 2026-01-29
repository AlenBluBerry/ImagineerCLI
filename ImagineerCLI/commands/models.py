"""
Models command for exploring available AI models and their capabilities.

View model information, costs, and capabilities.
"""

from ..utils import table, info, console, styled_output, Colors
from ..styles import list_styles


class ModelsCommand:
    """Display information about available models and their capabilities."""

    MODELS_INFO = {
        "gemini": {
            "name": "Google Gemini",
            "provider": "Google",
            "capabilities": ["Text", "Vision", "Code"],
            "free_tier": True,
            "strengths": ["Creative writing", "Analysis", "Multi-modal"],
        },
        "gpt": {
            "name": "GPT-4",
            "provider": "OpenAI",
            "capabilities": ["Text", "Vision", "Code"],
            "free_tier": False,
            "strengths": ["Reasoning", "Creativity", "Accuracy"],
        },
        "sd": {
            "name": "Stable Diffusion",
            "provider": "Stability AI",
            "capabilities": ["Image Generation"],
            "free_tier": False,
            "strengths": ["Fast generation", "Customizable", "Flexible"],
        },
    }

    def show_models(self) -> None:
        """Display all available models."""
        headers = ["Model", "Provider", "Capabilities", "Free Tier"]
        rows = []
        
        for model_id, info_dict in self.MODELS_INFO.items():
            rows.append([
                info_dict["name"],
                info_dict["provider"],
                ", ".join(info_dict["capabilities"]),
                "✓ Yes" if info_dict["free_tier"] else "✗ No"
            ])
        
        table(headers, rows, title="Available AI Models")

    def show_model_details(self, model: str) -> None:
        """
        Display detailed information about a model.
        
        Args:
            model: Model ID (gemini, gpt, sd)
        """
        if model not in self.MODELS_INFO:
            console.print(f"[red]Unknown model: {model}[/red]")
            return
        
        model_info = self.MODELS_INFO[model]
        
        details = {
            "Name": model_info["name"],
            "Provider": model_info["provider"],
            "Capabilities": ", ".join(model_info["capabilities"]),
            "Free Tier": "Yes" if model_info["free_tier"] else "No",
            "Strengths": ", ".join(model_info["strengths"]),
        }
        
        styled_output(details, title=f"{model_info['name']} Details")

    def show_styles(self) -> None:
        """Display all available style presets."""
        styles = list_styles()
        
        headers = ["Style", "Description", "Keywords"]
        rows = [
            [
                style["name"],
                style["description"],
                ", ".join(style["keywords"][:3]) + "..."
            ]
            for style in styles.values()
        ]
        
        table(headers, rows, title="Available Style Presets")


def models_command(action: str = "list", model: str = None) -> None:
    """
    CLI entry point for models command.
    
    Args:
        action: Action (list, info, styles)
        model: Model ID for detailed info
    """
    cmd = ModelsCommand()
    
    if action == "list":
        cmd.show_models()
    elif action == "info":
        if not model:
            from ..utils import prompt_input
            model = prompt_input("Enter model name (gemini, gpt, sd)")
        cmd.show_model_details(model)
    elif action == "styles":
        cmd.show_styles()
    else:
        console.print(f"[red]Unknown action: {action}[/red]")
