"""Hardcoded user preferences. Replace with user model later."""

CATEGORIES: list[str] = [
    "cs.AI",
    "cs.LG",
    "cs.CL",
]
KEYWORDS: list[str] = [
    "large language model",
    "transformer",
    "deep learning",
    "neural",
]
MIN_SCORE: int = 2


def build_arxiv_query() -> str:
    """Build arXiv query string from preferred categories."""
    return " OR ".join(f"cat:{c}" for c in CATEGORIES)
