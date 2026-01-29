"""
Security utilities for API key management.

Handles encryption, secure storage, and configuration of API keys.
"""

import os
import json
from pathlib import Path
from typing import Optional, Dict
import secrets
import hashlib

try:
    from cryptography.fernet import Fernet
except ImportError:
    Fernet = None


class SecurityManager:
    """Manages secure storage of API keys."""

    CONFIG_DIR = Path.home() / ".ai_cli"
    KEYS_FILE = CONFIG_DIR / "keys.enc"
    MASTER_KEY_FILE = CONFIG_DIR / ".master"

    def __init__(self):
        """Initialize security manager."""
        self.config_dir = self.CONFIG_DIR
        self.config_dir.mkdir(exist_ok=True, mode=0o700)
        self._cipher = None

    def _get_or_create_master_key(self) -> bytes:
        """
        Get or create the master encryption key.
        
        Returns:
            Master key bytes
        """
        if self.MASTER_KEY_FILE.exists():
            with open(self.MASTER_KEY_FILE, 'rb') as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(self.MASTER_KEY_FILE, 'wb') as f:
                f.write(key)
            os.chmod(self.MASTER_KEY_FILE, 0o600)
            return key

    def _get_cipher(self) -> 'Fernet':
        """
        Get or create cipher instance.
        
        Returns:
            Fernet cipher instance
        """
        if self._cipher is None:
            if not Fernet:
                raise ImportError("cryptography not installed. Install with: pip install cryptography")
            key = self._get_or_create_master_key()
            self._cipher = Fernet(key)
        return self._cipher

    def set_key(self, provider: str, api_key: str) -> None:
        """
        Store an encrypted API key.
        
        Args:
            provider: Provider name (gemini, openai, stability)
            api_key: The API key to store
        """
        keys = self._load_keys()
        keys[provider] = api_key
        self._save_keys(keys)

    def get_key(self, provider: str) -> Optional[str]:
        """
        Retrieve a decrypted API key.
        
        Args:
            provider: Provider name
            
        Returns:
            API key or None if not found
        """
        keys = self._load_keys()
        return keys.get(provider)

    def list_keys(self) -> Dict[str, bool]:
        """
        List all stored keys (without revealing values).
        
        Returns:
            Dict of provider names and whether key exists
        """
        keys = self._load_keys()
        return {provider: bool(key) for provider, key in keys.items()}

    def delete_key(self, provider: str) -> bool:
        """
        Delete a stored API key.
        
        Args:
            provider: Provider name
            
        Returns:
            True if deleted, False if not found
        """
        keys = self._load_keys()
        if provider in keys:
            del keys[provider]
            self._save_keys(keys)
            return True
        return False

    def _load_keys(self) -> Dict[str, str]:
        """
        Load and decrypt keys from file.
        
        Returns:
            Dict of provider names and API keys
        """
        if not self.KEYS_FILE.exists():
            return {}

        try:
            with open(self.KEYS_FILE, 'rb') as f:
                encrypted_data = f.read()
            
            cipher = self._get_cipher()
            decrypted_data = cipher.decrypt(encrypted_data)
            return json.loads(decrypted_data.decode())
        except Exception as e:
            raise RuntimeError(f"Failed to load keys: {e}")

    def _save_keys(self, keys: Dict[str, str]) -> None:
        """
        Encrypt and save keys to file.
        
        Args:
            keys: Dict of provider names and API keys
        """
        try:
            cipher = self._get_cipher()
            json_data = json.dumps(keys)
            encrypted_data = cipher.encrypt(json_data.encode())
            
            with open(self.KEYS_FILE, 'wb') as f:
                f.write(encrypted_data)
            os.chmod(self.KEYS_FILE, 0o600)
        except Exception as e:
            raise RuntimeError(f"Failed to save keys: {e}")

    @staticmethod
    def mask_key(api_key: str, visible_chars: int = 4) -> str:
        """
        Mask an API key for display.
        
        Args:
            api_key: The API key to mask
            visible_chars: Number of characters to show
            
        Returns:
            Masked API key string
        """
        if len(api_key) <= visible_chars:
            return "*" * len(api_key)
        return api_key[:visible_chars] + "*" * (len(api_key) - visible_chars)


# Global instance
_security_manager = None


def get_security_manager() -> SecurityManager:
    """
    Get or create the global security manager instance.
    
    Returns:
        SecurityManager instance
    """
    global _security_manager
    if _security_manager is None:
        _security_manager = SecurityManager()
    return _security_manager
