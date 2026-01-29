# 🎨 How to Install bb-ai-cli as a Global Command

Follow these steps to install the Creative AI CLI as a system-wide command that you can use from anywhere.

## Method 1: Install in Development Mode (Recommended)

This installs the package in editable mode, so changes are immediately reflected.

### Step 1: Navigate to Project Directory
```bash
cd c:\Users\Alen\AI_CLI
```

### Step 2: Activate Virtual Environment (if created)
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Step 3: Install the Package in Development Mode
```bash
pip install -e .
```

This installs `bb-ai-cli` and `bb_ai_cli` commands that work from anywhere.

### Step 4: Verify Installation
```bash
bb-ai-cli --version
# or
bb_ai_cli --version
```

You should see: `bb-ai-cli, version 0.1.0`

### Step 5: Configure API Key
```bash
bb-ai-cli config set-key gemini
```

### Step 6: Start Creating!
```bash
bb-ai-cli create image "Your prompt here"
```

---

## Method 2: Install in Production Mode

If you want to install without editable mode:

```bash
cd c:\Users\Alen\AI_CLI
pip install .
```

---

## Method 3: Install from Wheel (After Building)

```bash
cd c:\Users\Alen\AI_CLI

# Build the wheel
python -m build

# Install the wheel
pip install dist/bb_ai_cli-0.1.0-py3-none-any.whl
```

---

## Usage After Installation

Once installed, you can use the CLI from any directory:

### Create Assets
```bash
bb-ai-cli create image "A mountain landscape"
bb-ai-cli create ui --style glassmorphism "Dashboard"
bb-ai-cli create poster --model sd --style cyberpunk "Concert 2024"
```

### Manage API Keys
```bash
bb-ai-cli config set-key gemini
bb-ai-cli config set-key gpt
bb-ai-cli config list
```

### Explore Models & Styles
```bash
bb-ai-cli models list
bb-ai-cli models styles
bb-ai-cli models info gpt
```

### Get Help
```bash
bb-ai-cli --help
bb-ai-cli create --help
bb-ai-cli config --help
bb-ai-cli models --help
```

---

## Windows-Specific Setup

### Step 1: Open PowerShell as Administrator
Right-click PowerShell → "Run as administrator"

### Step 2: Navigate to Project
```powershell
cd C:\Users\Alen\AI_CLI
```

### Step 3: Create Virtual Environment
```powershell
python -m venv venv
```

### Step 4: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

If you get an error about execution policy, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 5: Install Dependencies
```powershell
pip install -e .
```

### Step 6: Test It Works
```powershell
bb-ai-cli --version
```

---

## Troubleshooting

### "Command not found"
1. Make sure you're in the virtual environment: `venv\Scripts\activate`
2. Make sure pip install worked: `pip list | grep bb-ai`
3. Try reinstalling: `pip install -e . --force-reinstall`

### "No API key configured"
Run: `bb-ai-cli config set-key gemini` and paste your API key

### "ModuleNotFoundError"
1. Reinstall: `pip install -e . --force-reinstall`
2. Check virtual environment is active

### "Permission denied" (on macOS/Linux)
Try: `pip install -e . --user`

---

## Uninstall

If you need to remove the CLI:

```bash
pip uninstall bb-ai-cli
```

---

## Verify Installation

After installation, you should see:

```bash
$ bb-ai-cli --help
Usage: bb-ai-cli [OPTIONS] COMMAND [ARGS]...

  ✨ Creative AI CLI (bb-ai-cli)
  
  Terminal meets aesthetics. Powerful. Playful. Beautiful.

Options:
  --version  Show the version and exit.
  --help     Show this message and exit.

Commands:
  create  Create creative assets.
  config  Manage API keys and settings.
  models  Explore AI models and capabilities.
```

---

## Next Steps

1. ✅ Install the package
2. ✅ Configure API key: `bb-ai-cli config set-key gemini`
3. ✅ Create something: `bb-ai-cli create image "Your prompt"`
4. ✅ Explore: `bb-ai-cli models list`

---

## File Changes Made

- ✅ `pyproject.toml` - Project configuration
- ✅ `setup.py` - Setup script
- ✅ `cli/main.py` - Updated entry point with correct function name
- ✅ `INSTALL.md` - This file

---

**That's it! You now have `bb-ai-cli` as a global command.** 🎨✨

Test it:
```bash
bb-ai-cli create image "A serene mountain landscape"
```
