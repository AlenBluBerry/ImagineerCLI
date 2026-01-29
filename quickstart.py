#!/usr/bin/env python
"""
Quick Start Example Script

Run this to see the Creative AI CLI in action.
"""

import sys
import os
from pathlib import Path

# Add CLI to path
sys.path.insert(0, str(Path(__file__).parent))

from ImagineerCLI.utils import splash, info, table, console
from ImagineerCLI.providers import list_providers
from ImagineerCLI.styles import list_styles


def main():
    """Display welcome and quick start info."""
    
    # Show splash
    splash()
    
    # Quick info
    console.print("[cyan bold]📖 Quick Start Guide[/cyan bold]\n")
    
    info("Welcome to Creative AI CLI!")
    
    # Available providers
    console.print("\n[bold magenta]🤖 Available Providers:[/bold magenta]")
    providers = list_providers()
    headers = ["Provider", "Shortcut"]
    rows = [[name, f"--model {name}"] for name in providers.keys()]
    table(headers, rows)
    
    # Available styles
    console.print("\n[bold magenta]🎨 Available Styles:[/bold magenta]")
    styles = list_styles()
    headers = ["Style", "Description"]
    rows = [[s["name"], s["description"]] for s in styles.values()]
    table(headers, rows)
    
    # Next steps
    console.print("\n[bold cyan]🚀 Next Steps:[/bold cyan]")
    console.print("""
1. Configure your API key:
   python main.py config set-key gemini

2. Create your first asset:
   python main.py create image "A serene mountain landscape"

3. Try with a style:
   python main.py create poster --style cyberpunk "Music festival 2024"

4. Explore available models:
   python main.py models list

📚 Read the docs:
   - README.md - Full documentation
   - SETUP.md - Installation guide
   - PROMPTING.md - Prompt engineering tips
   - ARCHITECTURE.md - Technical details
""")


if __name__ == "__main__":
    main()
