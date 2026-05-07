# ============================================================
# TITLE GENERATOR — LOCKED VERSION (DO NOT MODIFY)
# Style: Editorial / System Labels
# Purpose: Pinterest Phase-1 (Traffic + Trust)
# ============================================================

from groq import Groq
import config
import random
import re

client = Groq(api_key=config.GROQ_API_KEY)

# ============================================================
# HARD BLOCK LIST (LOCKED)
# ============================================================

BANNED_WORDS = [
    "how", "guide", "tips", "hack", "best", "ultimate",
    "free", "download", "learn", "step", "steps",
    "boost", "increase", "optimize", "scale fast",
    "money", "income", "passive", "sales",
    "strategy", "course", "ebook"
]

# ============================================================
# EDITORIAL ANCHORS (LOCKED)
# These define the brand voice floor.
# ============================================================

EDITORIAL_FRAGMENTS = [
    "Work That Scales",
    "Systems That Hold",
    "Automation Without Noise",
    "Built Once Reused",
    "Quiet Digital Systems",
    "Workflows That Last",
    "Products Built To Last",
    "Digital Work Simplified",
    "Behind The Scenes Systems",
    "Reliable Automation",
    "Calm Productivity Systems"
]

# ============================================================
# PROMPT (LOCKED)
# ============================================================

def build_prompt(n: int) -> str:
    return f"""
You are writing Pinterest pin titles for a calm, modern productivity brand.

Generate {n} short editorial-style titles about:
AI tools, automation, productivity systems, and digital workflows.

Rules:
- 2 to 5 words only
- No numbers
- No emojis
- No calls to action
- No marketing language
- No instructions or explanations
- No buzzwords
- Slightly incomplete phrasing
- Calm, confident, professional tone
- Must feel like a system label or saved note
- Titles should invite curiosity quietly
- Titles must stand alone without context

Good examples:
Work That Scales
Automation Without Noise
Systems That Hold
Built Once Reused
Quiet Digital Systems

Return one title per line only.
"""

# ============================================================
# VALIDATION (LOCKED)
# ============================================================

def is_valid(title: str) -> bool:
    if not title:
        return False

    title = title.strip()

    # word count
    words = title.split()
    if len(words) < 2 or len(words) > 5:
        return False

    # digits
    if re.search(r"\d", title):
        return False

    # punctuation discipline
    if title.endswith(".") or title.endswith("!"):
        return False

    # normalize unicode apostrophes
    normalized = title.replace("’", "'").lower()

    # banned language
    if any(bad in normalized for bad in BANNED_WORDS):
        return False

    # sentence-like structure check
    if re.search(r"\b(is|are|was|were|will|can|should)\b", normalized):
        return False

    return True


def clean_titles(lines: list[str]) -> list[str]:
    seen = set()
    cleaned = []

    for line in lines:
        t = line.strip()
        if not is_valid(t):
            continue

        key = t.lower()
        if key in seen:
            continue

        seen.add(key)
        cleaned.append(t)

    return cleaned

# ============================================================
# MAIN GENERATOR (LOCKED)
# ============================================================

def generate_titles(n: int = 50) -> list[str]:
    """
    Returns a list of Pinterest-safe editorial titles.
    Output is deterministic in structure and tone.
    """

    prompt = build_prompt(n)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.65,     # LOCKED: prevents hype / drift
        max_tokens=800
    )

    raw_lines = response.choices[0].message.content.split("\n")
    ai_titles = clean_titles(raw_lines)

    final = []

    # Always anchor with known-good editorial fragments
    seed_count = min(8, len(EDITORIAL_FRAGMENTS))
    final.extend(random.sample(EDITORIAL_FRAGMENTS, seed_count))

    for t in ai_titles:
        if len(final) >= n:
            break
        final.append(t)

    return final[:n]
