# ============================================================
# BOARD MAPPER — LOCKED
# Purpose: Pinterest board routing
# ============================================================

import re

BOARD_MAP = {
    "Automation Systems": {
        "weight": 3,
        "keywords": [
            "automation", "hands-off",
            "runs automatically", "no babysitting",
            "quietly", "background"
        ]
    },

    "Workflow Design": {
        "weight": 2,
        "keywords": [
            "workflow", "workflows",
            "repeatable", "process", "flow"
        ]
    },

    "Digital Systems": {
        "weight": 2,
        "keywords": [
            "system", "systems",
            "digital", "architecture",
            "infrastructure", "setup"
        ]
    },

    "Productivity Systems": {
        "weight": 1,
        "keywords": [
            "productivity", "focus",
            "calm", "clarity",
            "low friction"
        ]
    },

    "Quiet Work": {
        "weight": 3,
        "keywords": [
            "quiet", "behind the scenes",
            "without noise", "low maintenance"
        ]
    }
}

DEFAULT_BOARD = "Digital Systems"


def normalize(text: str) -> str:
    return re.sub(r"[^a-z\s]", " ", text.lower())


def contains_keyword(text: str, keyword: str) -> bool:
    return re.search(rf"\b{re.escape(keyword)}\b", text) is not None


def map_to_board(title: str, subtitle: str | None = None) -> str:
    content = title
    if subtitle:
        content += " " + subtitle

    text = normalize(content)
    scores = {}

    for board, data in BOARD_MAP.items():
        score = 0
        for kw in data["keywords"]:
            if contains_keyword(text, kw):
                score += data["weight"]
        scores[board] = score

    best_board = max(scores, key=scores.get)

    if scores[best_board] == 0:
        return DEFAULT_BOARD

    return best_board
