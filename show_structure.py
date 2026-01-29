"""
Project file structure visualization.
Run this to see the complete project tree.
"""

import os
from pathlib import Path

def show_tree(directory, prefix="", is_last=True):
    """Recursively print directory tree."""
    
    items = []
    try:
        for item in sorted(os.listdir(directory)):
            if item.startswith('.') and item not in ['.gitignore']:
                continue
            path = os.path.join(directory, item)
            if os.path.isdir(path):
                items.append((item, True))
            else:
                items.append((item, False))
    except PermissionError:
        return
    
    for i, (item, is_dir) in enumerate(items):
        is_last_item = (i == len(items) - 1)
        connector = "└── " if is_last_item else "├── "
        print(prefix + connector + item)
        
        if is_dir and item not in ['__pycache__', '.venv', 'venv']:
            extension = "    " if is_last_item else "│   "
            path = os.path.join(directory, item)
            show_tree(path, prefix + extension, is_last_item)


if __name__ == "__main__":
    print("Creative AI CLI - Project Structure\n")
    print("AI_CLI/")
    show_tree(".", "")
    
    print("\n" + "="*50)
    print("✅ Project Complete!")
    print("="*50)
    print("""
Key Directories:
  cli/              - Main CLI package
  cli/commands/     - CLI commands (create, config, models)
  cli/providers/    - AI provider implementations
  cli/utils/        - Utilities (security, formatting, prompts)
  cli/styles/       - Style presets for creative output

Main Files:
  main.py           - CLI entry point
  requirements.txt  - Python dependencies
  START_HERE.md     - Quick start guide
  README.md         - Full documentation
  SETUP.md          - Installation guide
  PROMPTING.md      - Prompt engineering tips
  ARCHITECTURE.md   - Technical design

Next Steps:
  1. Install: pip install -r requirements.txt
  2. Configure: python main.py config set-key gemini
  3. Create: python main.py create image "Your prompt"

Documentation:
  📖 START_HERE.md     - Start here!
  📖 README.md         - Full guide
  📖 SETUP.md          - Installation
  📖 PROMPTING.md      - Advanced prompting
  📖 ARCHITECTURE.md   - Technical details

Terminal wrappers:
  ai.bat              - Windows CLI wrapper
  ai                  - Unix/macOS CLI wrapper
""")
