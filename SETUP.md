# Creative AI CLI - Setup Guide

## System Requirements

- Windows 10+ / macOS 10.14+ / Linux (Ubuntu 18.04+)
- Python 3.9+
- Internet connection

## Installation Steps

### 1. Clone/Download Project
```bash
git clone <repository>
cd AI_CLI
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Get API Keys

You'll need API keys from providers you want to use. Each is optional - only set up what you need.

#### Google Gemini (Recommended - Free Tier Available)
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Get API Key"
3. Create or select a project
4. Copy your API key
5. Run: `python main.py config set-key gemini`
6. Paste the key when prompted

#### OpenAI GPT-4
1. Go to [OpenAI Platform](https://platform.openai.com/account/api-keys)
2. Create an API key
3. Copy the key
4. Run: `python main.py config set-key gpt`
5. Paste the key when prompted

#### Stability AI (Stable Diffusion)
1. Go to [Stability AI Dashboard](https://platform.stability.ai/account/keys)
2. Create an API key
3. Copy the key
4. Run: `python main.py config set-key sd`
5. Paste the key when prompted

### 5. Verify Installation
```bash
# Check if CLI is working
python main.py --version

# List available models
python main.py models list

# Check configured keys
python main.py config list
```

## Usage

### Basic Command
```bash
python main.py create <asset_type> "<prompt>" [options]
```

### Examples
```bash
# Create an image
python main.py create image "A futuristic city at night"

# Create a poster with specific style
python main.py create poster --model sd --style cyberpunk "Music festival"

# Create UI design
python main.py create ui --style glassmorphism "Fintech dashboard"

# Generate color palette
python main.py create palette "Luxury brand, warm tones"

# Create mood board
python main.py create moodboard --style editorial "Fashion inspiration"
```

## Configuration

### Managing API Keys
```bash
# Add a new key
python main.py config set-key gemini

# View masked key (for verification)
python main.py config get-key gemini

# List all configured keys
python main.py config list

# Delete a key
python main.py config delete-key gemini

# See all available providers
python main.py config providers
```

### Environment Variables (Optional)
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your-gemini-key
OPENAI_API_KEY=your-openai-key
STABILITY_API_KEY=your-stability-key
```

## Directory Structure

```
~/.ai_cli/                    # Config directory (created automatically)
├── keys.enc                  # Encrypted API keys
└── .master                   # Master encryption key
```

Keys are encrypted and never stored in plaintext.

## Available Asset Types

| Type | Description | Best Model |
|------|-------------|-----------|
| image | General images, graphics, thumbnails | Gemini or GPT |
| ui | UI/UX screens and components | Gemini or GPT |
| poster | Poster designs | Stable Diffusion |
| comic | Comic panels and storyboards | Gemini or GPT |
| fashion | Fashion design concepts | Gemini or GPT |
| moodboard | Visual mood boards | Gemini or GPT |
| wireframe | Layout wireframes | Gemini or GPT |
| palette | Color palettes | Gemini or GPT |
| typography | Typography pairings | Gemini or GPT |

## Available Style Presets

- **brutalist** - Raw, structural, minimal
- **glassmorphism** - Transparent, modern, soft
- **editorial** - Magazine-style, classic
- **cyberpunk** - Neon, futuristic, digital
- **minimal-luxury** - Refined, premium, elegant
- **retro** - Vintage, nostalgic, warm
- **futuristic** - Holographic, quantum, innovative

## Troubleshooting

### Issue: "ModuleNotFoundError"
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Issue: "No API key configured"
```bash
# Set up the key
python main.py config set-key <provider>
```

### Issue: API errors or rate limits
- Check your API key is valid
- Verify you have credits/quota
- Check provider status
- Try with a different provider

### Issue: Cryptography error on Windows
```bash
pip install --upgrade cryptography
```

## Advanced Usage

### Custom Options
```bash
# Adjust generation parameters
python main.py create image "prompt" --temperature 0.9 --max-tokens 4096

# Use specific model
python main.py create poster --model sd "Design concept"

# Combine style with custom options
python main.py create ui --style glassmorphism --temperature 0.5 "Login page"
```

## Tips for Best Results

1. **Be Specific**: More detailed prompts = better results
2. **Use Styles**: Presets guide the visual direction
3. **Choose Right Model**: 
   - Gemini: Great all-rounder, free tier
   - GPT: Best for complex reasoning
   - Stable Diffusion: Best for images
4. **Experiment**: Try different temperatures (0.1-1.0) for variation
5. **Reference**: Use style names in your prompt for consistency

## Need Help?

- Check [README.md](README.md) for command reference
- Run `python main.py --help` for command help
- Run `python main.py <command> --help` for specific command help

---

**Happy creating!** 🎨✨
