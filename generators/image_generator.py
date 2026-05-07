# ============================================================
# IMAGE GENERATOR — LOCKED VERSION (DO NOT MODIFY)
# Style: Editorial Asymmetric
# Purpose: Pinterest Phase-1 (Traffic + Trust)
# ============================================================

from PIL import Image, ImageDraw, ImageFont
import os
import random
import textwrap
import config

# ============================================================
# CANVAS (LOCKED)
# ============================================================

W, H = 1000, 1500                 # Pinterest vertical standard
LEFT_MARGIN = 120                # Editorial gutter
TOP_ANCHOR = 420                 # Vertical rhythm anchor

TEMPLATES_DIR = "assets/templates"
IMAGE_DIR = config.IMAGE_DIR

# ============================================================
# FONTS (LOCKED)
# ============================================================

FONT_BOLD = "assets/fonts/Montserrat-Bold.ttf"
FONT_REG = "assets/fonts/Montserrat-Regular.ttf"

# ============================================================
# TEXT UTILITIES (LOCKED)
# ============================================================

def wrap(text: str, width: int) -> str:
    """
    Wraps text into editorial multi-line blocks.
    Width is tuned for Pinterest readability.
    """
    return "\n".join(textwrap.wrap(text, width))


def dark_overlay(img: Image.Image, alpha: int = 110) -> None:
    """
    Adds contrast overlay to ensure text readability.
    Alpha is calibrated — DO NOT CHANGE.
    """
    overlay = Image.new("RGBA", img.size, (0, 0, 0, alpha))
    img.paste(overlay, (0, 0), overlay)


def fit_font(draw: ImageDraw.ImageDraw,
             text: str,
             max_width: int,
             start: int = 86,
             min_size: int = 56) -> ImageFont.FreeTypeFont:
    """
    Dynamically fits title text without overflow.
    Ensures consistent hierarchy across titles.
    """
    size = start
    while size >= min_size:
        font = ImageFont.truetype(FONT_BOLD, size)
        box = draw.multiline_textbbox((0, 0), text, font=font)
        if box[2] <= max_width:
            return font
        size -= 2

    return ImageFont.truetype(FONT_BOLD, min_size)

# ============================================================
# CONTEXT LABELS (LOCKED VOCABULARY)
# ============================================================

CONTEXT_LABELS = [
    "WORKFLOW NOTES",
    "SYSTEM SETUPS",
    "AUTOMATION IDEAS",
    "PRODUCTIVITY FILES",
    "DIGITAL SYSTEMS"
]

# Subtitle fallback ONLY — primary subtitles come from generator
FALLBACK_WHISPERS = [
    "Used daily",
    "Behind the scenes",
    "Running quietly",
    "Saved for later",
    "Built once"
]

# ============================================================
# BACKGROUND SELECTION (LOCKED)
# ============================================================

def load_background():
    """
    Selects a random background template.
    All templates MUST already conform to brand style.
    """
    templates = [
        f for f in os.listdir(TEMPLATES_DIR)
        if f.endswith(".png")
    ]

    if not templates:
        raise RuntimeError("No background templates found.")

    template = random.choice(templates)
    img = Image.open(os.path.join(TEMPLATES_DIR, template)).convert("RGBA")
    return img, template

# ============================================================
# CORE EDITORIAL LAYOUT (LOCKED)
# ============================================================

def draw_editorial_asymmetry(
    img: Image.Image,
    draw: ImageDraw.ImageDraw,
    title: str,
    subtitle: str | None = None
) -> None:
    """
    Editorial asymmetric layout.
    This function defines the brand visual language.
    DO NOT MODIFY without version bump.
    """

    # ---------- Context Label ----------
    label = random.choice(CONTEXT_LABELS)
    label_font = ImageFont.truetype(FONT_REG, 32)

    draw.text(
        (LEFT_MARGIN, TOP_ANCHOR),
        label,
        font=label_font,
        fill=(255, 255, 255, 140)
    )

    # ---------- Title ----------
    title = title.replace(".", "").strip().title()
    wrapped = wrap(title, 18)

    title_font = fit_font(
        draw,
        wrapped,
        max_width=520,
        start=84
    )

    title_y = TOP_ANCHOR + 44

    draw.multiline_text(
        (LEFT_MARGIN, title_y),
        wrapped,
        font=title_font,
        fill="white",
        spacing=8
    )

    # ---------- Subtitle / Whisper ----------
    whisper_text = subtitle if subtitle else random.choice(FALLBACK_WHISPERS)
    whisper_font = ImageFont.truetype(FONT_REG, 36)

    box = draw.multiline_textbbox(
        (LEFT_MARGIN, title_y),
        wrapped,
        font=title_font
    )

    whisper_y = box[3] + 18

    draw.text(
        (LEFT_MARGIN, whisper_y),
        whisper_text,
        font=whisper_font,
        fill=(255, 255, 255, 160)
    )

    # ---------- Brand Mark ----------
    brand_font = ImageFont.truetype(FONT_REG, 22)

    draw.text(
        (W - 180, H - 60),
        "Npryx AI",
        font=brand_font,
        fill=(255, 255, 255, 100)
    )

# ============================================================
# PUBLIC API (LOCKED)
# ============================================================

def generate_image(title: str, idx: int, subtitle: str | None = None):
    """
    Generates and saves a Pinterest pin image.

    Returns:
        (image_path, style_label)
    """
    os.makedirs(IMAGE_DIR, exist_ok=True)

    img, _ = load_background()
    dark_overlay(img)

    draw = ImageDraw.Draw(img)
    draw_editorial_asymmetry(img, draw, title, subtitle)

    path = f"{IMAGE_DIR}/pin_{str(idx).zfill(3)}.png"
    img.save(path)

    # Semantic style label (used downstream)
    return path, "editorial_asymmetric"
