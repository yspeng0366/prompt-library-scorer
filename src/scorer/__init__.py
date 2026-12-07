"""Public interface for the prompt‑library‑scorer package."""
from .scoring import (
    score_prompt,
    is_admitted,
    is_excellent,
)
from .purify import purify_library
from .report import generate_report

__all__ = [
    "score_prompt",
    "is_admitted",
    "is_excellent",
    "purify_library",
    "generate_report",
]
