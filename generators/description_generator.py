# ============================================================
# DESCRIPTION GENERATOR — LOCKED VERSION (DO NOT MODIFY)
# Style: Editorial / System Notes
# Purpose: Pinterest Phase-1 (Traffic + Trust)
# ============================================================

import random
import re

# ============================================================
# DESCRIPTION GRAMMAR BANK (LOCKED)
# ============================================================

LINE_1_TEMPLATES = {
    "automation": [
        "A background setup that runs with minimal attention.",
        "A system designed to keep work moving without oversight.",
        "An automation layer meant to operate quietly over time."
    ],
    "workflow": [
        "A repeatable workflow built to reduce daily friction.",
        "A structured flow designed for consistent execution.",
        "A workflow intended to stay useful long after setup."
    ],
    "systems": [
        "A digital system designed for long-term stability.",
        "A system built to support work without constant changes.",
        "A foundation meant to hold as complexity grows."
    ],
    "products": [
        "A reusable digital asset designed for ongoing use.",
        "A product structure focused on durability over trends.",
        "A digital setup meant to stay relevant over time."
    ],
    "general": [
        "A practical system designed to support daily work.",
        "A quiet structure built to simplify ongoing tasks.",
        "A dependable setup meant to reduce cognitive load."
    ]
}

LINE_2_TEMPLATES = {
    "automation": [
        "Often paired with AI tools and digital systems for reliability.",
        "Works well alongside modern AI tools in daily operations.",
        "Fits into digital systems where consistency matters."
    ],
    "workflow": [
        "Useful when working with AI tools across repeated tasks.",
        "Designed for focused work using modern digital systems.",
        "Supports structured work alongside AI-powered tools."
    ],
    "systems": [
        "Common in setups that rely on AI tools and digital infrastructure.",
        "Built for environments using modern digital systems.",
        "Pairs naturally with AI tools used over long periods."
    ],
    "products": [
        "Often used within AI-powered digital workflows.",
        "Fits into systems built around reusable digital products.",
        "Supports long-term use alongside AI tools."
    ],
    "general": [
        "Often used with AI tools in everyday digital work.",
        "Fits naturally into calm, system-driven workflows.",
        "Useful when building reliable digital systems."
    ]
}

# ============================================================
# CONTEXT INFERENCE (LOCKED)
# ============================================================

def infer_context(title: str) -> str:
    t = title.lower()

    if any(w in t for w in [
        "automation", "automated", "without noise", "hands-off"
    ]):
        return "automation"

    if any(w in t for w in [
        "workflow", "workflows", "flow"
    ]):
        return "workflow"

    if any(w in t for w in [
        "system", "systems"
    ]):
        return "systems"

    if any(w in t for w in [
        "product", "products", "asset"
    ]):
        return "products"

    return "general"

# ============================================================
# MAIN GENERATOR (LOCKED)
# ============================================================

def generate_description(title: str) -> str:
    """
    Returns a 2-line Pinterest description.
    Editorial, neutral, system-focused.
    Guaranteed no CTA, no hype, no title repetition.
    """

    context = infer_context(title)

    line1 = random.choice(LINE_1_TEMPLATES[context])
    line2 = random.choice(LINE_2_TEMPLATES[context])

    return f"{line1}\n{line2}"
