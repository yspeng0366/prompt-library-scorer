"""Rule‑based scoring utilities for prompts.

The scoring rubric consists of five dimensions with the following maximum
points:

* subject      – 25
* visual       – 25
* style        – 20
* detail       – 20
* reusability  – 10
"""

from __future__ import annotations
import re
from typing import Dict

# Maximum points per dimension (example values)
_SUBJECT_MAX = 25
_VISUAL_MAX = 25
_STYLE_MAX = 20
_DETAIL_MAX = 20
_REUSE_MAX = 10

# Simple keyword sets for deterministic heuristics
_SUBJECT_KEYWORDS = {
    "cat", "dog", "person", "character", "animal", "object", "scene",
    "vehicle", "landscape", "portrait", "city", "nature"
}
_VISUAL_KEYWORDS = {
    "bright", "dark", "colorful", "vivid", "monochrome", "blue",
    "red", "green", "shiny", "glossy", "soft", "sharp"
}
_STYLE_KEYWORDS = {
    "portrait", "landscape", "abstract", "realistic", "cartoon",
    "pixel", "minimal", "surreal", "vintage", "modern"
}
_DETAIL_PATTERN = re.compile(r"\b\d+(\.\d+)?\s*(cm|mm|inch|ft|kg|g|lb|%|seconds?|minutes?|hours?)\b", re.IGNORECASE)


def _score_dimension(matches: int, max_points: int, points_per_match: int = 5) -> int:
    """Return a capped score for a dimension."""
    return min(max_points, matches * points_per_match)


def score_prompt(prompt: str) -> Dict[str, int]:
    """Score a prompt across the five rubric dimensions.

    Parameters
    ----------
    prompt: str
        The prompt text to evaluate. Empty or whitespace‑only prompts receive a
        total score of 0.

    Returns
    -------
    dict
        Keys: ``subject``, ``visual``, ``style``, ``detail``, ``reusability``,
        ``total`` – all integer scores.
    """
    if not prompt or not prompt.strip():
        return {
            "subject": 0,
            "visual": 0,
            "style": 0,
            "detail": 0,
            "reusability": 0,
            "total": 0,
        }

    lowered = prompt.lower()
    words = set(re.findall(r"\b\w+\b", lowered))

    # Subject dimension
    subject_matches = len(_SUBJECT_KEYWORDS.intersection(words))
    subject_score = _score_dimension(subject_matches, _SUBJECT_MAX)

    # Visual dimension
    visual_matches = len(_VISUAL_KEYWORDS.intersection(words))
    visual_score = _score_dimension(visual_matches, _VISUAL_MAX)

    # Style dimension
    style_matches = len(_STYLE_KEYWORDS.intersection(words))
    style_score = _score_dimension(style_matches, _STYLE_MAX)

    # Detail dimension – count numeric + unit patterns
    detail_matches = len(_DETAIL_PATTERN.findall(prompt))
    detail_score = _score_dimension(detail_matches, _DETAIL_MAX)

    # Reusability dimension – placeholders like {name} or slash‑separated tokens
    reuse_score = 0
    if "{" in prompt and "}" in prompt:
        reuse_score += 5
    if "/" in prompt:
        reuse_score += 5
    reuse_score = min(_REUSE_MAX, reuse_score)

    total = subject_score + visual_score + style_score + detail_score + reuse_score

    return {
        "subject": subject_score,
        "visual": visual_score,
        "style": style_score,
        "detail": detail_score,
        "reusability": reuse_score,
        "total": total,
    }


def is_admitted(score_dict: Dict[str, int], admit_threshold: int = 80) -> bool:
    """Return ``True`` if the total score meets the admission threshold."""
    return score_dict.get("total", 0) >= admit_threshold


def is_excellent(score_dict: Dict[str, int], excellent_threshold: int = 90) -> bool:
    """Return ``True`` if the total score meets the excellence threshold."""
    return score_dict.get("total", 0) >= excellent_threshold
