# Creative AI CLI 🎨✨

A **Windows-first creative AI CLI** for designers, artists, and creative technologists. Terminal, but aesthetic. Powerful, but playful.

## Features

✨ **Expressive Design Commands**
- Create images, posters, UI screens, comic panels, fashion designs
- Generate color palettes, typography pairings, mood boards
- Professional, designer-ready output

🔐 **Security First (BYOK)**
- Bring your own API keys
- Encrypted local storage
- Never sends keys anywhere except the provider
- Secure configuration management

🎨 **Rich Visual Output**
- Beautiful terminal UI with Rich
- Syntax highlighting and styled panels
- Professional formatting
- Designer-friendly aesthetics

🧩 **Pluggable Provider System**
- Gemini (text, vision, code)
- OpenAI/GPT-4 (text, vision, DALL-E)
- Stability AI (Stable Diffusion)
- Easy to add new providers

## Installation

### Prerequisites
- Python 3.9+
- Windows, macOS, or Linux

### Setup

```bash
# Clone or download the project
cd AI_CLI

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Configure API keys
python main.py config set-key gemini
python main.py config set-key gpt
python main.py config set-key sd
```

## Quick Start

### Generate an Image
```bash
python main.py create image "A serene mountain landscape at sunset"
```

### Create a Poster Design
```bash
python main.py create poster --model sd --style cyberpunk "Product launch announcement"
```

### Design a UI Screen
```bash
python main.py create ui --style glassmorphism "Modern fintech dashboard"
```

### Generate Color Palette
```bash
python main.py create palette "Luxury brand identity, warm and premium"
```

### Generate Mood Board
```bash
python main.py create moodboard --style editorial "Fashion collection inspiration"
```

## Available Commands

### Create Assets
```
ai create <asset_type> [prompt] [options]

Asset Types:
  - image        Generate images (posters, thumbnails, graphics)
  - ui           Generate UI/UX screens and components
  - poster       Create poster designs
  - comic        Generate comic panels and storyboards
  - fashion      Design fashion concepts
  - moodboard    Build visual mood boards
  - wireframe    Create layout wireframes
  - palette      Generate color palettes
  - typography   Design typography pairings

Options:
  -m, --model    AI model: gemini (default), gpt, sd
  -s, --style    Style preset (see below)
  -t, --temperature  Temperature (0-1, default 0.7)
  --max-tokens   Maximum tokens for generation
```

### Configuration
```
ai config set-key <provider>        Configure API key for provider
ai config get-key <provider>        Show masked API key
ai config delete-key <provider>     Delete stored API key
ai config list                      List all configured keys
ai config providers                 Show available providers
```

### Models & Styles
```
ai models list                      List all available models
ai models info [model]              Show model details
ai models styles                    Show all style presets
```

## Style Presets

Pre-configured aesthetic styles for consistent, professional output:

### 🏗️ Brutalist
Raw, structural, minimal, geometric
- Keywords: industrial, structural, raw, architectural
- Mood: serious, strong, bold

### 🌡️ Glassmorphism
Frosted glass, transparency, soft blur, depth
- Keywords: glass, transparent, blur, layered
- Mood: modern, soft, ethereal

### 📰 Editorial
Magazine-style, typography-first, classic
- Keywords: magazine, typography, sophisticated, classic
- Mood: editorial, timeless, elegant

### 🌐 Cyberpunk
Neon, futuristic, high contrast, digital
- Keywords: neon, cyber, glitch, tech
- Mood: edgy, futuristic, digital

### 💎 Minimal Luxury
Refined, premium, understated elegance
- Keywords: luxury, premium, refined, whitespace
- Mood: exclusive, sophisticated, premium

### 🎞️ Retro
Vintage, nostalgic, warm, analog
- Keywords: vintage, analog, warm, 70s
- Mood: nostalgic, warm, playful

### 🚀 Futuristic
Holographic, quantum, forward-thinking
- Keywords: holographic, quantum, innovative
- Mood: innovative, technological, forward

## Architecture

```
AI_CLI/
├── cli/
│   ├── commands/
│   │   ├── create.py          # Asset creation command
│   │   ├── config.py          # Key management
│   │   └── models.py          # Model/style info
│   ├── providers/
│   │   ├── base.py            # Provider interface
│   │   ├── gemini.py          # Google Gemini
│   │   ├── openai.py          # OpenAI/GPT
│   │   ├── stability.py       # Stable Diffusion
│   │   └── __init__.py        # Provider registry
│   ├── utils/
│   │   ├── security.py        # Encrypted key storage
│   │   ├── formatter.py       # Rich UI components
│   │   ├── prompt_engine.py   # Prompt enhancement
│   │   └── __init__.py
│   ├── styles/
│   │   ├── presets.py         # Style definitions
│   │   └── __init__.py
│   └── __init__.py
├── main.py                     # CLI entry point
├── requirements.txt            # Dependencies
└── README.md                   # Documentation
```

## Security

### API Key Management
- Keys stored in `~/.ai_cli/keys.enc` (encrypted)
- Master key in `~/.ai_cli/.master` (secure storage)
- Never logged or transmitted except to provider
- File permissions: 0600 (readable/writable by owner only)

### Environment Variables
Optional: Set via `.env` file for automation
```
GEMINI_API_KEY=your-key
OPENAI_API_KEY=your-key
STABILITY_API_KEY=your-key
```

## Examples

### Complex Workflows

**Generate a poster concept with multiple variants:**
```bash
python main.py create poster --style cyberpunk "Music festival 2024"
```

**Create a design system color palette:**
```bash
python main.py create palette "B2B SaaS app, professional and approachable"
```

**Design fashion concepts:**
```bash
python main.py create fashion --style minimal-luxury "Sustainable streetwear collection"
```

**Generate UI mockups:**
```bash
python main.py create ui --model gpt --style glassmorphism "E-commerce checkout flow"
```

## Future Roadmap

- [ ] Workflow chaining: `create moodboard | remix | generate image`
- [ ] Export to Figma, PNG, Markdown, JSON
- [ ] Local model support
- [ ] Plugin system for custom providers
- [ ] Batch generation
- [ ] History and favorites
- [ ] Interactive UI with TUI
- [ ] Vision analysis for reference images
- [ ] Advanced prompt remixing

## Troubleshooting

### "No API key configured"
```bash
python main.py config set-key gemini
# Follow the prompts to enter your API key
```

### "Module not found" errors
```bash
pip install -r requirements.txt
```

### API errors
- Verify your API key is correct: `python main.py config get-key <provider>`
- Check provider status (API might be down)
- Ensure you have quota/credits remaining

## Contributing

This is a creative-first CLI. Focus on:
- Designer-friendly UX
- Beautiful output
- Intuitive commands
- Accessibility

## License

MIT

---

**Made for creative technologists, by creative technologists.**

Terminal, but aesthetic. 🎨✨
