# ============================================================
# TOPIC CLUSTER ASSIGNMENT — LOCKED
# Purpose: Internal taxonomy + analytics
# ============================================================

import re

TOPIC_CLUSTERS = {
    "automation_systems": [
        "automation", "automated", "without noise",
        "background", "always on", "hands-off"
    ],
    "productivity_systems": [
        "productivity", "focus", "calm",
        "daily work", "low friction"
    ],
    "workflow_design": [
        "workflow", "workflows", "process",
        "pipeline", "flow"
    ],
    "digital_products": [
        "product", "products", "digital",
        "asset", "assets", "template", "reused"
    ],
    "general_systems": []
}

def assign_cluster(title: str, subtitle: str | None = None) -> str:
    text = title.lower()
    if subtitle:
        text += " " + subtitle.lower()

    for cluster, keywords in TOPIC_CLUSTERS.items():
        for kw in keywords:
            if kw in text:
                return cluster

    return "general_systems"
