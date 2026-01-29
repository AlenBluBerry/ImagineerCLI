# Architecture & Design

## System Design Philosophy

**Terminal, but aesthetic. Powerful, but playful.**

This CLI is designed as a creative workstation, not an API wrapper. Every aspect prioritizes:

- **Expressiveness** - Commands read like creative actions
- **Designer-friendliness** - Beautiful output, intuitive interface
- **Context-awareness** - Smart defaults, helpful suggestions
- **Speed** - Fast iteration, minimal friction
- **Experimentation** - Easy to try variations

## Core Architecture

### 1. Provider System (Pluggable)

Each AI provider implements a unified interface:

```python
class BaseProvider:
    def text(prompt, options) -> str
    def image(prompt, options) -> str
    def vision(input, prompt) -> str
    def style(prompt, reference) -> str
```

**Providers:**
- `GeminiProvider` - Google Gemini
- `OpenAIProvider` - OpenAI/GPT-4
- `StabilityProvider` - Stable Diffusion

**Design benefits:**
- Add new providers without changing core logic
- Swap providers for same asset type
- Provider-agnostic command system

### 2. Command System (Semantic)

Commands map to creative workflows, not raw API calls:

- `create <asset_type>` - Asset generation (images, UI, posters, etc.)
- `config` - Key management
- `models` - Model/capability browsing

**Design benefits:**
- Commands feel like tools, not API calls
- Extensible without refactoring
- Clear separation of concerns

### 3. Security System (Encryption)

```
API Key Input
    ↓
Validation
    ↓
Encryption (Fernet)
    ↓
Secure Storage (~/.ai_cli/keys.enc)
```

**Features:**
- Encrypted local storage (never plaintext)
- Master key generation (first run)
- Per-provider key management
- Masked key display
- Secure deletion

### 4. UI System (Rich)

All output goes through Rich for consistent, beautiful formatting:

```python
# Result panels
output_panel(content, title)

# Status messages
success(message)
error(message)
warning(message)

# Interactive input
prompt_input(message)

# Data display
table(headers, rows)
styled_output(dict, title)
```

**Benefits:**
- Professional appearance
- Color-coded messages
- Readable code output
- Accessible formatting

### 5. Prompt Engineering (Smart)

`PromptEngine` enhances user prompts with context:

```python
# Enhance with style
enhance_text_prompt(prompt, role="UI Designer", style="glassmorphism")

# Create detailed image prompts
enhance_image_prompt(description, style, mood, details)

# Style transfer
style_transfer_prompt(concept, reference)
```

## Data Flow

### Asset Creation Flow

```
User Command
    ↓
Parse Arguments
    ↓
Get Security Manager → Retrieve API Key
    ↓
Get Provider Instance
    ↓
Enhance Prompt (Style + Context)
    ↓
Call Provider Method (text/image/vision)
    ↓
Format Output (Rich)
    ↓
Display Result
```

### Configuration Flow

```
User Command
    ↓
Parse Arguments
    ↓
Security Manager
    ├─ Get/Set/Delete/List Keys
    ├─ Encrypt/Decrypt
    ├─ File I/O
    └─ Validate
    ↓
Success/Error Response
```

## Extension Points

### Adding a New Provider

1. Create file: `cli/providers/myprovider.py`
2. Inherit from `BaseProvider`
3. Implement: `text()`, `image()`, `vision()`
4. Register in `providers/__init__.py`

```python
from .myprovider import MyProvider

PROVIDERS = {
    "my": MyProvider,
    # ...
}
```

### Adding a New Asset Type

1. Update `ASSET_TYPES` in `cli/commands/create.py`
2. Add enhancement logic in `_enhance_prompt()`
3. Add generation logic in `_generate()`

### Adding New Styles

1. Update `STYLE_PRESETS` in `cli/styles/presets.py`
2. Define colors, keywords, mood
3. Available immediately via `--style` flag

## Security Model

### Key Storage
- **Location:** `~/.ai_cli/keys.enc`
- **Format:** JSON, encrypted with Fernet (symmetric)
- **Permissions:** 0600 (owner read/write only)
- **Master Key:** Auto-generated, stored separately

### Key Never Leaves Your Machine
1. Stored encrypted locally
2. Only decrypted when needed
3. Only sent to official provider APIs
4. Never logged or cached elsewhere

### Future: Environment-Based
Optional `.env` support for automation/CI:
```
GEMINI_API_KEY=...
OPENAI_API_KEY=...
STABILITY_API_KEY=...
```

## Error Handling

Clean error messages for users:

```python
# Bad: "Connection error at socket layer"
# Good: "Failed to reach Gemini API. Check your connection."

error("Clear, actionable error message", title="Operation Name")
```

## Performance Considerations

- **Lazy Loading:** Providers only initialized when used
- **Streaming:** Ready for streaming responses (future)
- **Caching:** Can cache style presets, models info (future)
- **Timeout:** Configurable timeouts per provider

## Testing (Future)

```
tests/
├── test_providers/
├── test_commands/
├── test_utils/
└── test_security/
```

## Configuration Files

### `~/.ai_cli/keys.enc`
Encrypted API keys (Fernet symmetric encryption)

### `.env` (Optional)
Environment variables for automation

### `cli/styles/presets.py`
Style definitions (searchable, extensible)

## Dependencies

Minimal, intentional:
- **click** - CLI framework
- **rich** - Terminal UI
- **cryptography** - Key encryption
- **google-generativeai** - Gemini API
- **openai** - GPT API
- **requests** - HTTP client
- **pillow** - Image handling

## Scalability

### Current (v0.1)
- Single user, local machine
- ~5 asset types
- ~7 style presets

### Near Term (v0.2)
- Batch generation
- Workflow chaining
- Local model support
- Plugin system

### Future (v1.0)
- Multi-user (cloud)
- Advanced workflows
- Export integrations (Figma, etc.)
- Community themes/styles

## Design Decisions

### Why Click over Argparse?
- Better decorator syntax
- Built-in help generation
- More intuitive for groups/subcommands

### Why Rich over Print?
- Beautiful, accessible output
- Professional appearance
- Color/formatting consistency

### Why Fernet over RSA?
- Symmetric encryption sufficient (local only)
- Smaller key files
- Simpler implementation
- Adequate security model

### Why Modular Providers?
- Easy to add/remove/swap providers
- Test in isolation
- Future multi-provider chains
- Clear interface contracts

---

See [SETUP.md](SETUP.md) for installation and [README.md](README.md) for usage.
