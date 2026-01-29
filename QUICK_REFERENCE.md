# Creative AI CLI - Quick Reference Card

## 🚀 Installation (Copy & Paste)

```bash
cd c:\Users\Alen\AI_CLI
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## 🔑 Configure API Keys (Pick One or More)

```bash
# Google Gemini (FREE TIER AVAILABLE) - Recommended
python main.py config set-key gemini

# OpenAI GPT-4
python main.py config set-key gpt

# Stability AI (Stable Diffusion)
python main.py config set-key sd
```

## 🎨 Create Assets

### Basic Syntax
```bash
python main.py create <TYPE> "<PROMPT>"
```

### Types
```
image           - General images & graphics
ui              - UI/UX screens
poster          - Poster designs
comic           - Comic panels
fashion         - Fashion designs
moodboard       - Mood boards
wireframe       - Wireframes
palette         - Color palettes
typography     - Typography pairings
```

### Styles
```
--style brutalist        - Raw, structural
--style glassmorphism    - Modern, transparent
--style editorial        - Sophisticated
--style cyberpunk        - Neon, edgy
--style minimal-luxury   - Premium, refined
--style retro            - Vintage
--style futuristic       - Holographic, tech
```

## 💡 Example Commands

### Images
```bash
python main.py create image "Mountain landscape at sunset"
python main.py create image --model gpt "Abstract digital art"
```

### Posters
```bash
python main.py create poster --style cyberpunk "Music festival 2024"
python main.py create poster --model sd --style editorial "Product launch"
```

### UI Design
```bash
python main.py create ui --style glassmorphism "Fintech dashboard"
python main.py create ui --style minimal-luxury "E-commerce checkout"
```

### Creative Tools
```bash
python main.py create palette "Luxury brand identity"
python main.py create moodboard --style editorial "Fashion collection"
python main.py create typography "Tech startup"
python main.py create comic "Six-panel story"
python main.py create fashion "Sustainable streetwear"
```

## 🔧 Configuration

```bash
python main.py config set-key <provider>    # Add key
python main.py config get-key <provider>    # View masked key
python main.py config list                  # List all keys
python main.py config delete-key <provider> # Remove key
python main.py config providers             # Show available providers
```

## 🔍 Explore

```bash
python main.py models list                  # All models
python main.py models info <model>          # Model details
python main.py models styles                # All styles
```

## ⚙️ Advanced Options

```bash
# Temperature: 0.1 (consistent) to 1.0 (creative)
python main.py create image --temperature 0.9 "Very creative prompt"

# Max tokens: limit output length
python main.py create ui --max-tokens 2000 "Dashboard"

# Combine options
python main.py create poster \
  --model sd \
  --style cyberpunk \
  --temperature 0.7 \
  "Event poster"
```

## 📚 Documentation Files

```
START_HERE.md      ⭐ Quick overview (read first!)
README.md          Full user guide
SETUP.md           Installation details
PROMPTING.md       Prompt engineering tips
ARCHITECTURE.md    Technical design
PROJECT_COMPLETE.md Full project summary
```

## 🔒 Security

Your API keys are:
- ✅ Encrypted (Fernet)
- ✅ Stored locally (~/.ai_cli/keys.enc)
- ✅ Never logged
- ✅ Never sent except to provider APIs
- ✅ Easy to delete: `config delete-key <provider>`

## 🎯 Pro Tips

1. **Be Specific**: Detailed prompts = better results
2. **Use Styles**: Presets guide visual direction
3. **Choose Model**: Gemini (all-around), GPT (reasoning), SD (images)
4. **Experiment**: Try different temperatures (0.1-1.0)
5. **Refine**: Run multiple times with tweaks

## ❌ Common Commands That Won't Work (Yet)

These are in the roadmap but not yet implemented:
- `create moodboard | remix` (workflow chaining)
- `export --figma` (Figma export)
- `batch-generate` (batch creation)

## 🎓 Learning Path

1. **5 min**: Read START_HERE.md
2. **10 min**: Follow SETUP.md
3. **5 min**: Try first command
4. **15 min**: Read PROMPTING.md
5. **20 min**: Try different styles and models

## 📊 API Provider Comparison

| Provider | Best For | Free Tier | Speed |
|----------|----------|-----------|-------|
| Gemini | Text, vision, all-rounder | ✅ Yes | Fast |
| GPT-4 | Complex reasoning | ❌ No | Med |
| Stable Diffusion | Images | ❌ No | Fast |

## 🆘 Troubleshooting

### "No API key configured"
```bash
python main.py config set-key gemini
```

### "Module not found"
```bash
pip install -r requirements.txt
```

### "API error"
- Check your key: `python main.py config get-key <provider>`
- Verify you have credits/quota
- Check provider status (API might be down)

## 🎨 Style Quick Reference

```
Brutalist       → Geometric, industrial, raw
Glassmorphism   → Modern, layered, soft
Editorial       → Magazine, classic, sophisticated
Cyberpunk       → Neon, glitch, digital
Minimal Luxury  → Premium, elegant, refined
Retro           → Vintage, warm, 70s
Futuristic      → Holographic, quantum, tech
```

## 💻 CLI Shortcuts

```bash
# Windows
ai create image "prompt"           # If ai.bat is in PATH

# Unix/macOS
./ai create image "prompt"         # Run from project directory
ai create image "prompt"           # If ai is in PATH
```

## 📖 Getting Help

```bash
python main.py --help              # Overall help
python main.py create --help        # Create command help
python main.py config --help        # Config command help
python main.py models --help        # Models command help
```

## 🚀 Your First 3 Commands

```bash
# 1. Install
pip install -r requirements.txt

# 2. Configure
python main.py config set-key gemini

# 3. Create!
python main.py create image "A serene mountain landscape"
```

---

**Terminal, but aesthetic. Powerful, but playful.** 🎨✨

For full guides, see the documentation files in the project root.
