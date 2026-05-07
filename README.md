# Pinflow AI

**Automated Pinterest content pipeline for editorial-style pin creation.**

Pinflow AI is a production-grade Python pipeline that generates Pinterest-ready content at scale — including titles, subtitles, descriptions, board assignments, branded pin images, and a Canva-compatible bulk upload CSV. Designed for calm, editorial aesthetics with zero manual copywriting.

---

## What It Does

Pinflow AI automates the full Pinterest content lifecycle in a single command:

1. Generates editorial-style pin titles via Groq AI (Llama 3.3 70B)
2. Derives role-based subtitles using a deterministic grammar bank — no AI call required
3. Produces 2-line editorial descriptions tuned for trust and SEO relevance
4. Assigns each pin to a Pinterest board automatically via keyword scoring
5. Classifies pins into internal topic clusters for analytics and taxonomy
6. Renders 1000×1500px branded PNG images with asymmetric editorial layouts
7. Exports a Canva bulk-upload CSV with all pin metadata

---

## Project Structure

```
pinflow-ai/
│
├── run_pipeline.py              # Main entry point — orchestrates the full pipeline
├── config.py                    # API keys, output paths, generation settings
│
├── generators/
│   ├── title_generator.py       # Groq-powered editorial title generation
│   ├── subtitle_generator.py    # Deterministic role-based subtitle selection
│   ├── description_generator.py # Context-inferred 2-line pin descriptions
│   ├── board_mapper.py          # Keyword-weighted Pinterest board assignment
│   ├── topic_cluster.py         # Internal taxonomy classification
│   └── image_generator.py       # Pillow-based branded PIN image renderer
│
├── exporters/
│   └── csv_exporter.py          # Canva-compatible CSV writer
│
├── assets/
│   ├── images/                  # Generated pin PNGs (output)
│   ├── csv/                     # Exported CSV files (output)
│   ├── templates/               # Background PNG templates for image generation
│   └── fonts/                   # Montserrat font files (Bold + Regular)
│
└── prompts/
    ├── description.txt           # Description prompt reference
    └── title.txt                 # Title generation prompt reference
```

---

## Module Reference

### `title_generator.py` — AI Title Generation

Calls Groq's Llama 3.3 70B model to produce short, editorial-style Pinterest pin titles. Output is filtered through a strict validation layer before use.

**Key behaviors:**
- Generates titles of 2–5 words
- Bans marketing language, numbers, emojis, and calls to action
- Seeds output with locked `EDITORIAL_FRAGMENTS` to anchor brand voice
- Temperature locked at `0.65` to prevent hype drift
- Deduplicates output before returning

**Prompt style produces titles like:**
```
Work That Scales
Automation Without Noise
Systems That Hold
Quiet Digital Systems
```

---

### `subtitle_generator.py` — Role-Based Subtitle Selection

Fully deterministic. No API calls. Infers a subtitle role from the title and selects from a grammar bank while avoiding recent repetition.

**Role pools:**
| Role | Example subtitle |
|---|---|
| `effort` | "Runs quietly in the background" |
| `longevity` | "Built for long-term use" |
| `usage` | "Designed for repeatable work" |
| `fallback` | "Behind the scenes" |

**Anti-repeat logic:** Uses a rolling deque (`maxlen=10`) to prevent the same subtitle from appearing in adjacent pins.

---

### `description_generator.py` — Editorial Descriptions

Generates a 2-line description for each pin using template banks keyed by inferred content context.

**Context categories:** `automation`, `workflow`, `systems`, `products`, `general`

**Output style:** Calm, editorial, zero CTA. Guaranteed to avoid repeating the pin title. Example:

```
A background setup that runs with minimal attention.
Often paired with AI tools and digital systems for reliability.
```

---

### `board_mapper.py` — Pinterest Board Assignment

Routes each pin to a board using keyword-weighted scoring across the full title and subtitle content.

**Board map:**
| Board | Weight | Example keywords |
|---|---|---|
| Automation Systems | 3 | automation, hands-off, quietly |
| Quiet Work | 3 | quiet, behind the scenes, low maintenance |
| Workflow Design | 2 | workflow, repeatable, process |
| Digital Systems | 2 | system, digital, architecture |
| Productivity Systems | 1 | productivity, focus, calm |

Falls back to `Digital Systems` when no keywords match.

---

### `topic_cluster.py` — Internal Taxonomy

Assigns each pin to an internal cluster for analytics and downstream filtering. Not exposed in the CSV export — for internal use only.

**Clusters:** `automation_systems`, `productivity_systems`, `workflow_design`, `digital_products`, `general_systems`

---

### `image_generator.py` — Pin Image Renderer

Builds 1000×1500px branded PNG images using Pillow and Montserrat fonts. Each image uses an editorial asymmetric layout with a randomly selected background template.

**Layout elements:**
- Context label (e.g., `WORKFLOW NOTES`, `SYSTEM SETUPS`) — top anchor
- Title — large bold, auto-fitted to prevent overflow
- Subtitle — lighter weight, placed below title
- Brand mark — `Npryx AI` watermark, bottom-right
- Dark overlay — calibrated alpha `110` for contrast

**Output path:** `assets/images/pin_001.png` (zero-padded index)

---

### `csv_exporter.py` — Canva Bulk CSV

Writes a single CSV ready for Canva bulk upload.

**Columns exported:**
```
title | description | image_path | link | style
```

**Output path:** Configured via `config.OUTPUT_CSV`

---

## Installation

**Requirements:** Python 3.10+

```bash
# 1. Clone the repository
git clone https://github.com/<your-org>/pinflow-ai.git
cd pinflow-ai

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt
```

**Required assets (not included in repo):**
- `assets/templates/` — at least one `.png` background template (1000×1500px recommended)
- `assets/fonts/Montserrat-Bold.ttf`
- `assets/fonts/Montserrat-Regular.ttf`

Download Montserrat from [Google Fonts](https://fonts.google.com/specimen/Montserrat).

---

## Configuration

Edit `config.py` before running:

```python
import os

GROQ_API_KEY    = os.getenv("GROQ_API_KEY")   # Required
PINS_TO_GENERATE = 60                           # Number of pins to build
PRODUCT_LINK    = "https://your-link.com"      # Embedded in CSV export
IMAGE_DIR       = "assets/images"
CSV_DIR         = "assets/csv"
OUTPUT_CSV      = f"{CSV_DIR}/canva_bulk.csv"
```

**Set your Groq API key:**

```bash
# Windows
set GROQ_API_KEY=your_actual_key_here

# macOS / Linux
export GROQ_API_KEY=your_actual_key_here
```

Get a free Groq API key at [console.groq.com](https://console.groq.com).

---

## Usage

```bash
python run_pipeline.py
```

**Expected output:**
```
✅ Titles generated: 60
✅ Images saved to: assets/images/
✅ CSV ready: assets/csv/canva_bulk.csv
```

Each run produces a fresh batch of pins. Title generation uses mild randomness (`temperature=0.65`); subtitle and description selection are deterministic but shuffle-aware.

---

## Prompt Reference

The `prompts/` folder contains the canonical prompt templates used for generation.

### `prompts/title.txt` — Title Prompt Style Guide

```
You are a calm, editorial Pinterest creator.
Generate Pinterest pin titles about: AI tools, automation, productivity, digital products, modern work.

RULES:
- 3 to 6 words only
- No numbers, emojis, hype words, or calls to action
- Avoid marketing language
- Each title must feel like an insight, not a pitch
- Slightly incomplete to create curiosity
- Must look natural on a clean, premium Pinterest image

TONE: Editorial · Modern · Minimal · Confident but quiet

Return one title per line only.
```

### `prompts/description.txt` — Description Prompt Style Guide

```
Write a Pinterest SEO description for: TITLE: {title}

Include keywords naturally: AI tools, automation, passive income, digital products, productivity.

Rules:
- 2 short lines
- Friendly tone
- Include call to action
```

---

## Customization

| What to change | Where |
|---|---|
| Pin volume | `config.PINS_TO_GENERATE` |
| Product link in CSV | `config.PRODUCT_LINK` |
| Title prompt style or model | `generators/title_generator.py` — `build_prompt()` and `client` setup |
| Subtitle vocabulary | `generators/subtitle_generator.py` — role pool lists |
| Description templates | `generators/description_generator.py` — `LINE_1_TEMPLATES` / `LINE_2_TEMPLATES` |
| Board routing logic | `generators/board_mapper.py` — `BOARD_MAP` |
| Visual brand layout | `generators/image_generator.py` — `draw_editorial_asymmetry()` |
| Background images | `assets/templates/` — drop in new `.png` files |

> **Note:** Modules marked `LOCKED VERSION — DO NOT MODIFY` contain calibrated logic that defines brand style, validation behavior, or anti-repeat mechanics. Modify these only with a clear understanding of downstream effects.

---

## Dependencies

```
groq
pillow
```

Full list in `requirements.txt`. Install with:

```bash
pip install -r requirements.txt
```

---

## Output Files

| File | Description |
|---|---|
| `assets/images/pin_001.png` … | Branded 1000×1500px pin images |
| `assets/csv/canva_bulk.csv` | Canva-ready bulk upload file |

---

## Recommended `.gitignore`

```
venv/
__pycache__/
assets/images/
assets/csv/
.env
```

Add `assets/templates/` and `assets/fonts/` to `.gitignore` only if you do not want brand assets in version control.

---

## Why Pinflow AI

Pinterest rewards consistent visual identity and keyword-relevant descriptions. Manual pin creation at scale is slow and inconsistent. Pinflow AI solves both problems:

- **Consistency** — every pin follows the same editorial grammar and visual layout
- **Scale** — 60 production-ready pins generated in under a minute
- **Zero creative fatigue** — no manual copywriting, no blank-canvas decisions
- **Canva-ready** — CSV exports directly into Canva bulk upload without reformatting

Ideal for digital product creators, automation-focused solopreneurs, and content marketers building trust-first Pinterest funnels.

---

## License

Private — all rights reserved. Do not distribute without permission.