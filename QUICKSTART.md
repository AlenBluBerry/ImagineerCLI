# 🚀 bb-ai-cli - Quick Installation Guide

## ⚡ 5-Minute Quick Start

### Windows
```bash
cd c:\Users\Alen\AI_CLI
install.bat
```

Then:
```bash
bb-ai-cli config set-key gemini
bb-ai-cli create image "Your prompt here"
```

### macOS/Linux
```bash
cd ~/AI_CLI  # or wherever you cloned it
chmod +x install.sh
./install.sh
```

Then:
```bash
bb-ai-cli config set-key gemini
bb-ai-cli create image "Your prompt here"
```

---

## 📋 Manual Installation (Step-by-Step)

### Step 1: Navigate to Project
```bash
cd c:\Users\Alen\AI_CLI
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install the Package
```bash
pip install -e .
```

### Step 5: Verify Installation
```bash
bb-ai-cli --version
```

You should see: `bb-ai-cli, version 0.1.0`

### Step 6: Set Up API Key
```bash
bb-ai-cli config set-key gemini
# Paste your Gemini API key when prompted
```

### Step 7: Try It!
```bash
bb-ai-cli create image "A serene mountain landscape"
```

---

## 🎯 Usage Examples

Once installed, you can use `bb-ai-cli` from anywhere:

### Create Assets
```bash
# Simple image
bb-ai-cli create image "A serene mountain landscape"

# Poster with style
bb-ai-cli create poster --style cyberpunk "Music festival 2024"

# UI with glassmorphism
bb-ai-cli create ui --style glassmorphism "Fintech dashboard"

# Color palette
bb-ai-cli create palette "Luxury brand identity"

# Fashion design
bb-ai-cli create fashion "Sustainable streetwear collection"

# Comic panels
bb-ai-cli create comic "Six-panel story"

# Mood board
bb-ai-cli create moodboard --style editorial "Fashion collection"

# Typography
bb-ai-cli create typography "Tech startup brand"

# Wireframe
bb-ai-cli create wireframe "App layout"
```

### Configuration
```bash
# Add more API keys
bb-ai-cli config set-key gpt          # OpenAI
bb-ai-cli config set-key sd           # Stable Diffusion

# View configured keys
bb-ai-cli config list

# Show specific key (masked)
bb-ai-cli config get-key gemini

# Delete a key
bb-ai-cli config delete-key gemini
```

### Explore Models & Styles
```bash
# List all models
bb-ai-cli models list

# Get model info
bb-ai-cli models info gpt

# Show all styles
bb-ai-cli models styles
```

### Get Help
```bash
bb-ai-cli --help
bb-ai-cli create --help
bb-ai-cli config --help
bb-ai-cli models --help
```

---

## 🎨 Available Options

### Models (`--model` or `-m`)
- `gemini` - Google Gemini (default, free tier)
- `gpt` - OpenAI GPT-4
- `sd` - Stable Diffusion

### Styles (`--style` or `-s`)
- `brutalist` - Raw, structural
- `glassmorphism` - Modern, transparent
- `editorial` - Sophisticated
- `cyberpunk` - Neon, edgy
- `minimal-luxury` - Premium, refined
- `retro` - Vintage, warm
- `futuristic` - Holographic, tech

### Other Options
- `--temperature` - Creativity level (0.1-1.0, default 0.7)
- `--max-tokens` - Output limit (default 2048)

---

## 🔑 API Keys

You need at least one API key to use the CLI.

### Get Free API Keys

**Google Gemini (FREE TIER)** - Recommended
```
1. Go to https://makersuite.google.com/app/apikey
2. Click "Get API Key"
3. Copy the key
4. Run: bb-ai-cli config set-key gemini
5. Paste the key
```

**OpenAI GPT-4**
```
1. Go to https://platform.openai.com/account/api-keys
2. Create an API key
3. Copy it
4. Run: bb-ai-cli config set-key gpt
5. Paste it
```

**Stability AI (Stable Diffusion)**
```
1. Go to https://platform.stability.ai/account/keys
2. Create an API key
3. Copy it
4. Run: bb-ai-cli config set-key sd
5. Paste it
```

---

## ✅ Verification Checklist

After installation, verify everything works:

- [ ] Command exists: `bb-ai-cli --version`
- [ ] Help works: `bb-ai-cli --help`
- [ ] API key set: `bb-ai-cli config list`
- [ ] Can create: `bb-ai-cli create image "test"`

---

## 🆘 Troubleshooting

### "bb-ai-cli: command not found"
1. Make sure virtual environment is activated
2. Try reinstalling: `pip install -e . --force-reinstall`
3. Make sure you're in the right directory

### "No module named 'cli'"
1. Make sure you're in the project directory
2. Reinstall: `pip install -e .`

### "No API key configured"
```bash
bb-ai-cli config set-key gemini
```

### "Permission denied" (macOS/Linux)
```bash
pip install -e . --user
```

---

## 📁 What Was Changed

The package was converted to a proper installable CLI:

- ✅ `setup.py` - Setup configuration
- ✅ `pyproject.toml` - Project metadata  
- ✅ `MANIFEST.in` - Package manifest
- ✅ `cli/main.py` - Updated entry point
- ✅ `install.bat` - Windows auto-installer
- ✅ `install.sh` - Unix/macOS auto-installer
- ✅ `INSTALL.md` - Detailed installation guide
- ✅ `QUICKSTART.md` - This file

---

## 🎯 Next Steps

1. ✅ Install the package
2. ✅ Configure API key
3. ✅ Create your first asset
4. ✅ Explore different styles
5. ✅ Read `README.md` for advanced features

---

## 📞 Getting Help

- **Installation issues?** → See `INSTALL.md`
- **Usage questions?** → See `README.md`
- **Prompt tips?** → See `PROMPTING.md`
- **Architecture?** → See `ARCHITECTURE.md`

---

**You're all set!** 🎨✨

```bash
bb-ai-cli create image "Your first creative masterpiece"
```
