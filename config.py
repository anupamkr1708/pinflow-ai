import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

PINS_TO_GENERATE = 60

BASE_DIR = "assets"
IMAGE_DIR = os.path.join(BASE_DIR, "images")
CSV_DIR = os.path.join(BASE_DIR, "csv")

OUTPUT_CSV = os.path.join(CSV_DIR, "canva_bulk.csv")

PRODUCT_LINK = "https://yourgumroad.com/ai-pack"

# FONT_DIR = "assets/fonts"

# FONT_TITLE = f"{FONT_DIR}/Montserrat-Bold.ttf"
# FONT_SUB = f"{FONT_DIR}/Montserrat-SemiBold.ttf"
# FONT_CTA = f"{FONT_DIR}/Montserrat-Medium.ttf"


def ensure_dirs():
    os.makedirs(IMAGE_DIR, exist_ok=True)
    os.makedirs(CSV_DIR, exist_ok=True)
