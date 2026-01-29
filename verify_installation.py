#!/usr/bin/env python
"""
Verification script for bb-ai-cli installation.
Run this to check if everything is set up correctly.
"""

import subprocess
import sys
from pathlib import Path


def check_python_version():
    """Check if Python version is 3.9+"""
    print("✓ Checking Python version...", end=" ")
    if sys.version_info >= (3, 9):
        print(f"✓ Python {sys.version.split()[0]}")
        return True
    else:
        print(f"✗ Python {sys.version.split()[0]} (requires 3.9+)")
        return False


def check_pip_installed():
    """Check if pip is installed"""
    print("✓ Checking pip...", end=" ")
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            check=True,
        )
        print("✓ pip installed")
        return True
    except Exception as e:
        print(f"✗ pip not found: {e}")
        return False


def check_package_installed():
    """Check if bb-ai-cli is installed"""
    print("✓ Checking bb-ai-cli installation...", end=" ")
    try:
        result = subprocess.run(
            ["bb-ai-cli", "--version"],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            print(f"✓ {result.stdout.strip()}")
            return True
        else:
            print("✗ bb-ai-cli command not found")
            return False
    except FileNotFoundError:
        print("✗ bb-ai-cli command not found")
        return False


def check_cli_help():
    """Check if CLI help works"""
    print("✓ Checking CLI help...", end=" ")
    try:
        result = subprocess.run(
            ["bb-ai-cli", "--help"],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0 and "creative" in result.stdout.lower():
            print("✓ Help system works")
            return True
        else:
            print("✗ Help system failed")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def check_config_command():
    """Check if config command works"""
    print("✓ Checking config command...", end=" ")
    try:
        result = subprocess.run(
            ["bb-ai-cli", "config", "--help"],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            print("✓ Config command works")
            return True
        else:
            print("✗ Config command failed")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def check_api_keys():
    """Check if API keys can be listed"""
    print("✓ Checking key management...", end=" ")
    try:
        result = subprocess.run(
            ["bb-ai-cli", "config", "list"],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            print("✓ Key management works")
            return True
        else:
            print("✗ Key management failed")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def check_models_command():
    """Check if models command works"""
    print("✓ Checking models command...", end=" ")
    try:
        result = subprocess.run(
            ["bb-ai-cli", "models", "list"],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            print("✓ Models command works")
            return True
        else:
            print("✗ Models command failed")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def main():
    """Run all verification checks"""
    print("\n" + "="*50)
    print("  bb-ai-cli Installation Verification")
    print("="*50 + "\n")

    checks = [
        ("Python Version", check_python_version),
        ("Pip", check_pip_installed),
        ("bb-ai-cli Installation", check_package_installed),
        ("CLI Help", check_cli_help),
        ("Config Command", check_config_command),
        ("Key Management", check_api_keys),
        ("Models Command", check_models_command),
    ]

    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"✗ {name}: {e}")
            results.append((name, False))

    # Summary
    print("\n" + "="*50)
    passed = sum(1 for _, result in results if result)
    total = len(results)
    print(f"  Results: {passed}/{total} checks passed")
    print("="*50 + "\n")

    if passed == total:
        print("✅ All checks passed! You're ready to use bb-ai-cli\n")
        print("Next steps:")
        print("  1. Configure API key: bb-ai-cli config set-key gemini")
        print("  2. Create something: bb-ai-cli create image 'Your prompt'")
        print("  3. Explore: bb-ai-cli models list\n")
        return 0
    else:
        print("⚠️  Some checks failed. Please see INSTALL.md for help.\n")
        failed = [name for name, result in results if not result]
        print("Failed checks:")
        for name in failed:
            print(f"  - {name}")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
