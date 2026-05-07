import random
import re
from collections import deque

# =========================
# LOCKED SUBTITLE GRAMMAR
# =========================

USAGE_SUBTITLES = [
    "Used daily without effort",
    "Designed for repeatable work",
    "Fits into daily systems"
]

LONGEVITY_SUBTITLES = [
    "Built for long-term use",
    "Designed once, reused over time",
    "Stable by design"
]

EFFORT_SUBTITLES = [
    "No babysitting required",
    "Runs quietly in the background",
    "Low maintenance systems"
]

FALLBACK_SUBTITLES = [
    "Quietly useful",
    "Behind the scenes",
    "Designed simply"
]

ROLE_POOLS = {
    "usage": USAGE_SUBTITLES,
    "longevity": LONGEVITY_SUBTITLES,
    "effort": EFFORT_SUBTITLES,
    "fallback": FALLBACK_SUBTITLES
}

# =========================
# FEED MEMORY (ANTI-REPEAT)
# =========================

RECENT_SUBTITLES = deque(maxlen=10)
RECENT_ROLES = deque(maxlen=2)

# =========================
# ROLE DETECTION
# =========================

def infer_role(title: str) -> str:
    t = title.lower()

    if any(w in t for w in ["automation", "quiet", "hands-off", "without noise"]):
        return "effort"

    if any(w in t for w in ["built", "reuse", "last", "hold"]):
        return "longevity"

    if any(w in t for w in ["workflow", "workflows", "system", "systems"]):
        return "usage"

    return "fallback"


def title_tokens(title: str):
    return set(re.findall(r"[a-z]+", title.lower()))


# =========================
# MAIN GENERATOR
# =========================

def generate_subtitle(title: str) -> str:
    role = infer_role(title)
    title_words = title_tokens(title)

    # avoid repeating same role back-to-back
    if RECENT_ROLES and role == RECENT_ROLES[-1]:
        role = "fallback"

    pool = ROLE_POOLS.get(role, FALLBACK_SUBTITLES)

    candidates = [
        s for s in pool
        if s not in RECENT_SUBTITLES
        and not any(w in title_words for w in s.lower().split())
    ]

    if not candidates:
        candidates = FALLBACK_SUBTITLES

    subtitle = random.choice(candidates)

    RECENT_SUBTITLES.append(subtitle)
    RECENT_ROLES.append(role)

    return subtitle
