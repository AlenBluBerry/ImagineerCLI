# Prompt Engineering Guide

## Philosophy

"Great prompts, great results."

This guide helps you craft prompts that get professional-quality output from the Creative AI CLI.

## Anatomy of a Great Prompt

### 1. **Role Context** (Optional)
Who are you? What's your expertise?

```
As a UI/UX designer specializing in fintech...
As a fashion designer focused on sustainable wear...
As a concept artist for sci-fi games...
```

### 2. **Specific Description**
What exactly do you want? Be visual and concrete.

```
❌ Bad: "A nice poster"
✅ Good: "A concert poster for a synthwave music festival with a retro neon aesthetic"

❌ Bad: "Design a UI"
✅ Good: "A modern investment app dashboard with a glassmorphic card-based layout"
```

### 3. **Style/Mood** (Optional)
How should it feel? What's the vibe?

```
Style: Editorial Luxury
Mood: Sophisticated, timeless, premium
Atmosphere: Minimalist with generous whitespace
```

### 4. **Constraints** (Optional)
What are the limits? What matters?

```
Constraints:
- Mobile-first responsive
- Accessibility: WCAG AA compliant
- Color palette: Earth tones only
- Must include logo in header
```

### 5. **Quality/Details** (Optional)
How finished should it be?

```
Quality: High-end, production-ready
Details: Include typography specs, color values, spacing
Reference: Premium B2B SaaS design patterns
```

## Asset-Type Specific Guides

### 🖼️ Image Generation

**What works:**
```
A serene Japanese garden in autumn with golden light filtering through maple leaves,
reflected in a still pond. Mood: peaceful, contemplative. Art style: oil painting.
Quality: detailed, museum-quality.
```

**Details to include:**
- Subject (what)
- Setting (where)
- Time/Lighting (when/how)
- Style (artistic medium)
- Mood/Atmosphere
- Quality level

### 🎨 Poster Design

**What works:**
```
Concert poster for Synthwave Festival 2024.
Aesthetic: 80s retro futurism with neon colors.
Elements: Bold typography, digital landscapes, silhouetted figures.
Composition: Asymmetric, high energy.
Colors: Hot pink, cyan, purple, black background.
Typography: Tech-forward, angular fonts.
```

**Details to include:**
- Event/Product (what)
- Time period/Aesthetic
- Visual elements
- Composition style
- Color palette
- Typography direction

### 💻 UI/UX Design

**What works:**
```
Mobile app login screen for a meditation app.
Style: Glassmorphism with soft gradients.
Color scheme: Calming blues and purples.
Elements: Email/password fields, biometric login option, sign-up link.
Atmosphere: Peaceful, welcoming, minimalist.
Interaction hints: Subtle shadows and hover states.
```

**Details to include:**
- Screen purpose (what)
- Device/Platform
- Style preset
- Color palette
- Key UI elements
- User flow/interactions
- Atmosphere

### 👗 Fashion Design

**What works:**
```
Sustainable streetwear jacket design.
Aesthetic: Modern minimalist with subtle cultural influences.
Materials: Organic cotton, recycled polyester.
Fit: Oversized, unisex, modular pockets.
Details: Geometric stitching, sustainable dye, natural textures.
Color: Earth tones - sage, sand, charcoal.
Target: Young urban creative professionals.
```

**Details to include:**
- Garment type
- Aesthetic/Trend
- Materials
- Fit/Construction
- Details/Features
- Color palette
- Target audience

### 🎭 Comic/Storyboard

**What works:**
```
Comic panel sequence showing a detective discovering a crucial clue.
Panel 1: Wide shot - dark office, rain outside
Panel 2: Close-up - character notices something unusual
Panel 3: Dramatic close-up - eyes widening
Panel 4: Reaction - determined expression

Style: Film noir with high contrast shadows.
Mood: Tense, revelatory.
```

**Details to include:**
- Scene breakdown (panel by panel)
- Wide/close-up shots
- Action/expression
- Lighting/Mood
- Visual style
- Emotional arc

### 🎨 Color Palette Generation

**What works:**
```
Professional color palette for a luxury fintech startup.
Aesthetic: Minimal, premium, trustworthy.
Mood: Sophisticated, modern, aspirational.
Contrast: High enough for accessibility.
Primary: Deep navy, metallic gold.
Secondary: Soft grays, whites.
Accent: Emerald green for growth/trust.
Psychology: Stability, luxury, innovation.
```

**Details to include:**
- Brand/Industry
- Aesthetic
- Mood/Psychology
- Primary colors
- Secondary colors
- Accent colors
- Accessibility requirements

### 🎯 Mood Board

**What works:**
```
Spring/Summer 2024 fashion mood board.
Theme: "Eco-conscious elegance"
Aesthetics:
- Natural materials (linen, hemp, organic cotton)
- Earthy color palette (terracotta, sage, cream)
- Minimalist silhouettes
- Sustainable production details
- Vintage inspiration with modern twist

Mood: Aspirational yet accessible, conscious luxury.
Influences: Scandinavian minimalism, Japanese craftsmanship, sustainable fashion.
```

**Details to include:**
- Theme/Season
- Aesthetics (multiple)
- Color direction
- Inspirations/References
- Mood
- Target audience/use case

## Pro Tips

### 1. **Be Visual, Not Technical**
```
❌ "Generate an SVG icon using sans-serif principles"
✅ "Create a bold, minimalist icon for a climate app - simple geometric shapes, earthy colors"
```

### 2. **Use Comparisons**
```
"Style: Like a Wes Anderson film but for UI design"
"Mood: Think luxury hotel lobby but digital"
"Aesthetic: Crossover between brutalism and glassmorphism"
```

### 3. **Specify Constraints**
```
"Maximum 3 colors"
"Mobile-first, no more than 2 rows"
"Strict grid, 8px baseline"
"Accessible contrast, WCAG AA minimum"
```

### 4. **Include References** (Future)
```
"Reference: Apple's latest design language"
"Inspired by: Bauhaus movement principles"
"Similar to: Stripe's design system"
```

### 5. **Describe the Feeling**
```
"Makes the user feel: Inspired, capable, less overwhelmed"
"Emotional response: Calm clarity"
"First impression: 'Oh, this is professional'"
```

## Common Mistakes

### ❌ Too Vague
```
"Create something beautiful"
"Make a nice design"
"Something trendy"
```
**Fix:** Be specific about what, how, and why.

### ❌ Too Long
```
[Entire design brief document]
```
**Fix:** Summarize key points, use bullets.

### ❌ Conflicting Requirements
```
"Luxury but also affordable-looking"
"Bold but also minimalist"
"Fun and professional"
```
**Fix:** Clarify the balance or add nuance.

### ❌ Technical Instead of Creative
```
"Use RGB(255, 0, 0)"
"Set line-height to 1.5"
"Use SVG format"
```
**Fix:** Describe the visual result, not the technical implementation.

## Prompt Templates

### Image Prompt Template
```
[Subject] in [Setting]
Time/Lighting: [When/How]
Style: [Artistic medium/Aesthetic]
Mood: [Emotional atmosphere]
Details: [Specific elements to include]
Quality: [Production level]
```

### UI Design Prompt Template
```
[Screen Type] for [App/Platform]
Style: [Style preset or description]
Layout: [Primary composition]
Elements: [Key UI components]
Interactions: [Hover/active states]
Color Palette: [Colors]
Atmosphere: [Feeling/mood]
```

### Fashion Prompt Template
```
[Garment Type] design
Aesthetic: [Style direction]
Material: [Fabric/Materials]
Fit: [How it should fit]
Details: [Special features]
Color: [Palette]
Target: [Who wears it]
```

## Using the CLI with Good Prompts

### Quick Start
```bash
python main.py create image "A minimalist geometric landscape at sunset, style: abstract modernism"
```

### With Options
```bash
python main.py create poster \
  --model sd \
  --style cyberpunk \
  "Electronic music festival, 2024, neon aesthetic"
```

### Iterative Refinement
```bash
# First attempt
python main.py create ui --style glassmorphism "Dashboard mockup"

# Refine
python main.py create ui \
  --style glassmorphism \
  --temperature 0.5 \
  "Dashboard for investment app, cards layout, soft blues"

# Further refinement
python main.py create ui \
  --style minimal-luxury \
  --temperature 0.3 \
  "Premium investment dashboard: glassmorphic cards, soft blue gradient, accessibility-first"
```

## Temperature & Variation

- **Temperature 0.1-0.3:** Conservative, consistent, deterministic
- **Temperature 0.5-0.7:** Balanced, creative, predictable
- **Temperature 0.8-1.0:** Wild, experimental, high variance

Use lower temp for refinement, higher for exploration.

---

Remember: **The quality of your output is directly proportional to the clarity of your input.**

Great prompts = Great designs. 🎨✨
