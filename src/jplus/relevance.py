import arxiv

from jplus.preferences import CATEGORIES, KEYWORDS, MIN_SCORE


def score_paper(result: arxiv.Result) -> int:
    """Score a paper against preferences. Higher = more relevant."""
    score = 0
    text = f"{result.title} {result.summary}".lower()

    for kw in KEYWORDS:
        if kw.lower() in text:
            score += 1

    for cat in result.categories:
        if cat in CATEGORIES:
            score += 1
        if cat == result.primary_category and cat in CATEGORIES:
            score += 1

    return score


def filter_papers(results: list[arxiv.Result]) -> list[arxiv.Result]:
    """Return only papers with score >= MIN_SCORE."""
    return [r for r in results if score_paper(r) >= MIN_SCORE]
