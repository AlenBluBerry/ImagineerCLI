"""
Configuration command for managing API keys and settings.

Users configure their providers and manage their keys here.
"""

from typing import Optional
from ..utils import (
    get_security_manager, success, error, warning, info,
    table, prompt_input, styled_output, Colors, console
)
from ..providers import list_providers


class ConfigCommand:
    """Handle API key configuration and settings."""

    def __init__(self):
        """Initialize the config command."""
        self.security = get_security_manager()

    def set_key(self, provider: str, api_key: Optional[str] = None) -> None:
        """
        Store an API key for a provider.
        
        Args:
            provider: Provider name (gemini, gpt, sd)
            api_key: Optional API key (prompts if not provided)
        """
        if api_key is None:
            api_key = prompt_input(f"Enter API key for {provider}")
            if not api_key:
                error("API key cannot be empty")
                return
        
        try:
            self.security.set_key(provider, api_key)
            success(f"API key for {provider} saved securely!")
        except Exception as e:
            error(f"Failed to save API key: {e}")

    def get_key(self, provider: str) -> None:
        """
        Display a masked API key.
        
        Args:
            provider: Provider name
        """
        try:
            api_key = self.security.get_key(provider)
            if api_key:
                masked = self.security.mask_key(api_key)
                info(f"API key for {provider}: {masked}")
            else:
                warning(f"No API key configured for {provider}")
        except Exception as e:
            error(f"Failed to retrieve API key: {e}")

    def delete_key(self, provider: str) -> None:
        """
        Delete a stored API key.
        
        Args:
            provider: Provider name
        """
        confirmation = prompt_input(f"Delete API key for {provider}? (yes/no)")
        if confirmation.lower() == "yes":
            try:
                deleted = self.security.delete_key(provider)
                if deleted:
                    success(f"API key for {provider} deleted")
                else:
                    warning(f"No API key found for {provider}")
            except Exception as e:
                error(f"Failed to delete API key: {e}")
        else:
            info("Deletion cancelled")

    def list_keys(self) -> None:
        """Display all configured API keys (masked)."""
        try:
            keys = self.security.list_keys()
            if not keys:
                info("No API keys configured yet")
                return
            
            headers = ["Provider", "Status"]
            rows = [
                [provider, "✓ Configured" if configured else "✗ Not configured"]
                for provider, configured in keys.items()
            ]
            table(headers, rows, title="API Key Configuration")
            
        except Exception as e:
            error(f"Failed to list API keys: {e}")

    def show_providers(self) -> None:
        """Display all available providers."""
        providers = list_providers()
        
        headers = ["Provider", "Shortcut", "Type"]
        rows = [
            [
                name,
                "--model " + name,
                "Text & Vision" if name == "gemini" else "Text & Vision" if name == "gpt" else "Image Generation"
            ]
            for name in providers.keys()
        ]
        
        table(headers, rows, title="Available Providers")
        info("Configure keys with: config set-key <provider>")


def config_command(action: str, provider: Optional[str] = None, **kwargs) -> None:
    """
    CLI entry point for config command.
    
    Args:
        action: Action to perform (set-key, get-key, delete-key, list, providers)
        provider: Provider name (for set-key, get-key, delete-key)
        **kwargs: Additional arguments
    """
    cmd = ConfigCommand()
    
    try:
        if action == "set-key":
            if not provider:
                provider = prompt_input("Enter provider name (gemini, gpt, sd)")
            api_key = kwargs.get("api_key")
            cmd.set_key(provider, api_key)
        
        elif action == "get-key":
            if not provider:
                provider = prompt_input("Enter provider name")
            cmd.get_key(provider)
        
        elif action == "delete-key":
            if not provider:
                provider = prompt_input("Enter provider name")
            cmd.delete_key(provider)
        
        elif action == "list":
            cmd.list_keys()
        
        elif action == "providers":
            cmd.show_providers()
        
        else:
            error(f"Unknown config action: {action}")
    
    except Exception as e:
        error(f"Config error: {e}")
