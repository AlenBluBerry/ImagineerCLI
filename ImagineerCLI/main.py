"""
Creative AI CLI - Main entry point

A terminal-based creative workstation for designers, artists, and creative technologists.
Built with Python, Rich, and pluggable AI providers.

Usage:
    imgcli create image --model gemini --style cyberpunk "A futuristic cityscape"
    imgcli config set-key gpt
    imgcli models list
"""

import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)

import click
from pathlib import Path

from ImagineerCLI.utils import splash, Colors, console
from ImagineerCLI.commands import create_command, config_command, models_command


@click.group()
@click.version_option(version="0.1.0", prog_name="imgcli")
def cli():
    """
    ✨ Creative AI CLI (imgcli)
    
    Terminal meets aesthetics. Powerful. Playful. Beautiful.
    """
    pass


@cli.command()
@click.argument("asset_type")
@click.argument("prompt", required=False)
@click.option("--model", "-m", default="gemini", help="AI model (gemini, gpt, sd)")
@click.option("--style", "-s", default=None, help="Style preset (brutalist, glassmorphism, etc.)")
@click.option("--temperature", "-t", type=float, default=0.7, help="Generation temperature")
@click.option("--max-tokens", type=int, default=2048, help="Maximum tokens for generation")
def create(asset_type, prompt, model, style, temperature, max_tokens):
    """
    Create creative assets.
    
    ASSET_TYPE: image, ui, poster, comic, fashion, moodboard, wireframe, palette, typography
    
    Examples:
        imgcli create image "A serene mountain landscape"
        imgcli create poster --model sd --style cyberpunk "Product announcement"
        imgcli create ui --style glassmorphism "Fintech dashboard"
    """
    if not prompt:
        from ImagineerCLI.utils import prompt_input
        prompt = prompt_input("Enter your creative prompt")
    
    create_command(
        asset_type=asset_type,
        model=model,
        prompt=prompt,
        style=style,
        temperature=temperature,
        max_tokens=max_tokens
    )


@cli.group()
def config():
    """Manage API keys and settings."""
    pass


@config.command("set-key")
@click.argument("provider", required=False)
@click.option("--key", "-k", default=None, help="API key (will prompt if not provided)")
def set_key(provider, key):
    """Configure API key for a provider."""
    config_command(action="set-key", provider=provider, api_key=key)


@config.command("get-key")
@click.argument("provider", required=False)
def get_key(provider):
    """Display masked API key."""
    config_command(action="get-key", provider=provider)


@config.command("delete-key")
@click.argument("provider", required=False)
def delete_key(provider):
    """Delete a stored API key."""
    config_command(action="delete-key", provider=provider)


@config.command("list")
def list_keys():
    """List all configured API keys."""
    config_command(action="list")


@config.command("providers")
def show_providers():
    """Show all available providers."""
    config_command(action="providers")


@cli.group()
def models():
    """Explore AI models and capabilities."""
    pass


@models.command("list")
def list_models():
    """List all available models."""
    models_command(action="list")


@models.command("info")
@click.argument("model", required=False)
def model_info(model):
    """Show detailed model information."""
    models_command(action="info", model=model)


@models.command("styles")
def show_styles():
    """Show all available style presets."""
    models_command(action="styles")


@cli.command()
def splash_screen():
    """Display the splash screen."""
    splash()


def main():
    """Main entry point."""
    cli()


if __name__ == "__main__":
    main()
