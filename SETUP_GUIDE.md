# 📝 Installation & Setup - Complete Guide

## ✨ What's Changed

The CLI has been converted from a simple Python script to a **proper installable package** that can be used as a global command: `bb-ai-cli`

### Before
```bash
python main.py create image "prompt"
```

### After
```bash
bb-ai-cli create image "prompt"
```

---

## 📦 New Files Added

### Installation Configuration
- **`setup.py`** - Traditional setuptools configuration
- **`pyproject.toml`** - Modern Python project configuration
- **`MANIFEST.in`** - Package data manifest

### Installation Scripts
- **`install.bat`** - Automated Windows installer
- **`install.sh`** - Automated Unix/macOS installer

### Installation Guides
- **`INSTALL.md`** - Detailed installation instructions
- **`QUICKSTART.md`** - Quick setup guide (this file)

### Code Updates
- **`cli/main.py`** - Updated with proper entry point

---

## 🚀 Installation Methods

### Method 1: Automatic (Easiest)

**Windows:**
```bash
cd c:\Users\Alen\AI_CLI
install.bat
```

**macOS/Linux:**
```bash
cd ~/AI_CLI
chmod +x install.sh
./install.sh
```

This will:
1. Create virtual environment
2. Activate it
3. Install the package
4. Verify installation

### Method 2: Manual (Step-by-Step)

```bash
# Navigate to project
cd c:\Users\Alen\AI_CLI

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install the package
pip install -e .

# Verify
bb-ai-cli --version
```

### Method 3: Production Installation

```bash
pip install .
```

(without `-e`, changes won't be reflected without reinstalling)

---

## 🎯 Quick Start (5 Minutes)

### Step 1: Install
```bash
cd c:\Users\Alen\AI_CLI
python -m venv venv
venv\Scripts\activate
pip install -e .
```

### Step 2: Configure
```bash
bb-ai-cli config set-key gemini
# Paste your API key
```

### Step 3: Create
```bash
bb-ai-cli create image "A mountain landscape at sunset"
```

That's it! 🎉

---

## 📋 Command Reference

After installation, use `bb-ai-cli` from anywhere:

### Creating Assets
```bash
bb-ai-cli create <TYPE> "<PROMPT>" [OPTIONS]

Types: image, ui, poster, comic, fashion, moodboard, wireframe, palette, typography
```

### Managing Keys
```bash
bb-ai-cli config set-key <provider>     # Add key
bb-ai-cli config get-key <provider>     # View (masked)
bb-ai-cli config list                   # List all
bb-ai-cli config delete-key <provider>  # Remove
```

### Exploring
```bash
bb-ai-cli models list       # All models
bb-ai-cli models info <m>   # Model details
bb-ai-cli models styles     # All styles
```

### Help
```bash
bb-ai-cli --help
bb-ai-cli create --help
bb-ai-cli config --help
bb-ai-cli models --help
```

---

## 💻 System Requirements

- **Python:** 3.9 or higher
- **OS:** Windows, macOS, Linux
- **RAM:** 2GB+
- **Internet:** Required for API calls

---

## 🔑 API Keys Setup

### Option 1: During CLI Use
```bash
bb-ai-cli config set-key gemini
# Paste your key when prompted
```

### Option 2: Environment Variables
Create a `.env` file in the project directory:
```
GEMINI_API_KEY=your-key-here
OPENAI_API_KEY=your-key-here
STABILITY_API_KEY=your-key-here
```

### Option 3: Direct Command
```bash
bb-ai-cli config set-key gemini --key "your-key-here"
```

---

## 🎨 Usage Examples

```bash
# Image generation
bb-ai-cli create image "Sci-fi landscape"

# Poster design
bb-ai-cli create poster --style cyberpunk "Festival poster"

# UI mockup
bb-ai-cli create ui --style glassmorphism "Dashboard"

# Color palette
bb-ai-cli create palette "Luxury brand colors"

# With temperature control
bb-ai-cli create image --temperature 0.9 "Creative concept"

# Using different model
bb-ai-cli create poster --model sd "Product design"

# Multiple options
bb-ai-cli create ui \
  --model gpt \
  --style minimal-luxury \
  --temperature 0.5 \
  "Premium dashboard"
```

---

## ✅ Verification Steps

Verify everything is working:

```bash
# 1. Check version
bb-ai-cli --version
# Output: bb-ai-cli, version 0.1.0

# 2. Check help
bb-ai-cli --help
# Output: Click command help

# 3. Check config
bb-ai-cli config list
# Output: Configured providers

# 4. Test creation (if API key is set)
bb-ai-cli create image "test"
```

---

## 🆘 Common Issues

### Issue: "Command not found"
**Solution:**
```bash
# Make sure virtual environment is active
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Reinstall the package
pip install -e . --force-reinstall
```

### Issue: "No API key configured"
**Solution:**
```bash
bb-ai-cli config set-key gemini
# Follow prompts to enter your API key
```

### Issue: "ModuleNotFoundError: No module named 'cli'"
**Solution:**
```bash
cd c:\Users\Alen\AI_CLI
pip install -e .
```

### Issue: "Permission denied" (macOS/Linux)
**Solution:**
```bash
pip install -e . --user
```

---

## 📚 Documentation Files

- **START_HERE.md** - Quick overview
- **README.md** - Full user guide
- **PROMPTING.md** - Prompt engineering tips
- **ARCHITECTURE.md** - Technical design
- **INSTALL.md** - Detailed installation
- **QUICKSTART.md** - This file

---

## 🔄 Updating the Package

If you make changes to the code:

```bash
# Since you installed with `-e` (editable), changes take effect immediately
# Just edit the files and run the command again

bb-ai-cli create image "test"  # Will use updated code
```

To reinstall after major changes:
```bash
pip install -e . --force-reinstall
```

---

## 🗑️ Uninstalling

To remove the CLI:

```bash
pip uninstall bb-ai-cli
```

This removes the command but leaves your project files intact.

---

## 🚀 Advanced Setup

### Adding to System PATH (Windows)

If `bb-ai-cli` doesn't work from other directories:

1. Run PowerShell as Administrator
2. Find your virtual environment path (usually `c:\Users\Alen\AI_CLI\venv\Scripts`)
3. Add it to PATH

Or use the full path:
```bash
c:\Users\Alen\AI_CLI\venv\Scripts\bb-ai-cli create image "test"
```

### Creating Aliases (Unix/macOS)

Add to your `.bashrc` or `.zshrc`:
```bash
alias ai='bb-ai-cli'
```

Then use:
```bash
ai create image "test"
ai config list
```

---

## ✨ You're Ready!

Everything is set up. Start creating:

```bash
bb-ai-cli create image "Your first masterpiece"
```

---

**Questions?** See the other documentation files or run `bb-ai-cli --help`

**Terminal, but aesthetic. Powerful, but playful.** 🎨✨
