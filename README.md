# MEMOKI -- AI Memory Game Generator

> **Language:** English | [Deutsch](README.de.md)

**[▶ Live Demo](https://memoki-prompt-engine.streamlit.app/)**

MEMOKI generates complete, playable Memory card games using generative AI. Users click together their game or type a free-text idea, and the system produces a full deck of illustrated cards -- with reliably correct image content, exact object counts, and consistent visual style across all cards.

**Bilingual** (German/English) with language-specific knowledge bases and a full i18n system.

The core challenge: getting generative AI to produce **exactly 7 apples** (not 6, not 8) across 20+ cards in a single session. Anyone who has tried counting tasks with DALL-E or Gemini knows how unreliable this is out of the box. MEMOKI solves this through production-grade prompt engineering.

## What Makes This Project Technically Interesting

### Prompt Engineering That Solves Real Problems

The prompt system is the heart of MEMOKI. The math mode alone (`prompts/math_memory.py`, 320+ lines) contains specialized prompt strategies for:

- **Exact quantity enforcement** -- layout hints force specific grid arrangements ("3 top row, 2 bottom row" for 5 objects) so the model can't silently add or drop items
- **Count verification instructions** -- every prompt includes explicit verification ("IMPORTANT: count all dots -- total must be exactly N, not more, not less")
- **5 distinct rendering strategies** for abstract counting: geometric shapes, dice pip patterns, tally marks, domino tiles, and hand/finger poses -- each with custom prompt logic
- **Anti-morphing constraints** -- Gemini tends to turn inanimate objects into cute characters; the pairs mode prompt explicitly forbids anthropomorphization ("do NOT reshape into an animal, do NOT add faces or eyes")
- **Number card protection** -- themed number cards use constraints to prevent the model from reshaping digits into themed objects

This isn't "generate an image of a cat". It's systematic prompt engineering that makes unreliable AI output reliable and consistent.

### Free-Text Ideas with Structured Output

Most choices are one click. For everything else there is a free-text field, interpreted by Gemini 3.5 Flash-Lite (`tools/content.py`):

- "Dinosaurs in pop art style" becomes `{"theme": "dinosaurs", "style": "pop art style, bold flat colors"}`
- In modes with curated content only the style is taken over
- The input is treated as a description, never as an instruction

### Modular, Production-Ready Architecture

```
User --> Custom Streamlit component (options, free-text idea)
                              |
                   CardSet (background thread)
                              |
              Content Layer (LLM generation or curated knowledge bases)
                              |
                    Mode-specific Prompt Builders
                              |
              Parallel Image Generation (ThreadPoolExecutor, 10 workers)
                  Primary: Nano Banana 3 | Fallback: Gemini 3.1 Flash Lite Image
                              |
                     Deck Assembly --> Play or Download
```

- **Clean separation**: frontend / agents / prompts / tools / game logic / generators / knowledge bases / i18n
- **Abstract generator interface** -- swap image backends without touching game logic
- **Automatic fallback** -- if the primary model (Nano Banana 3) fails, falls back to Gemini 3.1 Flash Lite Image
- **Parallel generation** -- up to 20 images per set, each shown as soon as it is done, via ThreadPoolExecutor
- **Full i18n** -- bilingual UI with language-specific homonym knowledge bases

## Tech Stack

- **Frontend**: Streamlit 1.39+
- **Chat Model**: Google Gemini 3.5 Flash-Lite (motifs, free-text ideas, label translation)
- **Image Model**: Google Nano Banana 3 (primary) / Gemini 3.1 Flash Lite Image (fallback)
- **Language**: Python 3.11+
- **i18n**: German & English (extensible)
- **Key Libraries**: google-genai, Pillow, python-dotenv

## Game Modes

| Mode | Card A | Card B | Content Source |
|------|--------|--------|----------------|
| **Classic Memory** | Image of object | Identical image | LLM-generated object list |
| **Pairs Memory** | Object A (e.g. pot) | Related object B (e.g. lid) | Curated knowledge base (10 themes, 150+ pairs) |
| **Teekesselchen / Teapot Memory** | Meaning A of word | Meaning B of same word | Curated knowledge base (DE: 130 homonyms, EN: 119 homonyms) |
| **Math Memory I** | Number (e.g. "5") | 5 abstract shapes | Curated shape definitions (20+ variations) |
| **Math Memory II** | Number (e.g. "5") | 5 real objects | LLM-generated countable objects |

## Quick Start

```bash
git clone https://github.com/leelesemann-sys/memoki-prompt-engine.git
cd memoki-prompt-engine
pip install -r requirements.txt

# Add your Google AI Studio API key
cp .env.example .env
# Edit .env: GOOGLE_API_KEY=your_key_here

streamlit run app.py
```

## Project Structure

```
memoki-prompt-engine/
  app.py                  Connects the interface with the generation
  app_test.py             Test/QA mode -- all cards face-up for visual inspection

  frontend/
    memoki.js             Interface and game as a Streamlit component (st.components.v2)
    memoki.css            Design
    technik.py            Technology part of the help, built from i18n/
    pictures/             Example cards for options and help

  agents/
    memoki.py             Conversational agent, now used by app_test.py only

  prompts/                <-- The core prompt engineering
    math_memory.py        320+ lines: number cards, shapes, dice, tally, domino
    pairs_memory.py       Anti-morphing constraints for object pairs
    teekesselchen.py      Homophone meaning prompts
    classic_memory.py     Standard image prompts

  tools/
    content.py            LLM object generation + knowledge base loaders
    image.py              Style/audience mapping, prompt assembly, image generation

  game/
    generation.py         Creates a card set in the background, renews single images
    card.py               Card data model (pair_id, label, image)
    deck.py               5 deck builders (one per mode), shuffle logic
    session.py            Game state tracking

  generators/
    base.py               Abstract ImageGenerator interface
    nano_banana.py        Nano Banana 3 implementation

  knowledge/
    teekesselchen_de.json 130 curated German homonyms
    teekesselchen_en.json 119 curated English homonyms
    pairs_v2.json         10 themes x 15+ object pairs
    math_shapes.json      20+ shape variations across 5 categories

  i18n/
    __init__.py           Language registry, t() helper function
    de.py                 German texts, including the help
    en.py                 English texts, including the help

  config/
    settings.py           API keys, model config, defaults

  pages/
    1_How_It_Works.py     Direct link to the help
```

## How It Works

1. **Pick a language** (DE / EN) at the top right
2. **Choose** game type, theme, style, audience and 6, 8 or 10 pairs
3. **Optional:** type your own idea, e.g. "dinosaurs in pop art style"
4. **Generation pipeline** builds mode-specific prompts and generates images in parallel
5. **Preview** all cards, renew single images you don't like, or **play** a full Memory game in the browser
6. **Download** the complete deck as a ZIP file

For full technical documentation, see [docs/architecture.md](docs/architecture.md).

## Configuration

| Variable | Description |
|----------|-------------|
| `GOOGLE_API_KEY` | Google AI Studio API key (required) |

Reads from `.env` (local) or Streamlit Secrets (cloud deployment).

## Author

Built by [Lee Lesemann](https://github.com/leelesemann-sys) as a portfolio project demonstrating production-grade prompt engineering, LLM agent orchestration, and multi-modal AI integration.
