"""Pure‑function implementation of the weekly purification logic."""

from __future__ import annotations
from typing import List, Dict, Any, Optional

# Default configuration values (example)
_DEFAULT_ADMIT_THRESHOLD = 80
_DEFAULT_EXCELLENT_THRESHOLD = 90
_DEFAULT_MAX_AGE_DAYS = 90
_DEFAULT_MIN_SCORE_TO_KEEP = 60


def _load_config(config: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """Merge user config with defaults."""
    defaults = {
        "admit_threshold": _DEFAULT_ADMIT_THRESHOLD,
        "excellent_threshold": _DEFAULT_EXCELLENT_THRESHOLD,
        "max_age_days": _DEFAULT_MAX_AGE_DAYS,
        "min_score_to_keep": _DEFAULT_MIN_SCORE_TO_KEEP,
    }
    if config is None:
        return defaults
    merged = defaults.copy()
    merged.update(config)
    return merged


def purify_library(
    entries: List[Dict[str, Any]],
    now: Optional[int] = None,
    config: Optional[Dict[str, Any]] = None,
) -> Dict[str, List[Any]]:
    """Determine promotion, demotion, expiration and retention for entries.

    The function is side‑effect free – it returns a new mapping describing the
    actions that *should* be taken.  No I/O is performed here.

    Parameters
    ----------
    entries:
        List of entry dictionaries.  Each entry must contain:
        ``id`` (hashable), ``score`` (int), ``last_used_days_ago`` (int),
        ``status`` (one of ``candidate``, ``admitted``, ``excellent``).
    now:
        Current day counter (unused in this simplified implementation).
    config:
        Optional configuration dictionary overriding default thresholds.

    Returns
    -------
    dict
        Keys ``promoted``, ``demoted``, ``expired``, ``kept`` – each a list of
        entry ids.
    """
    cfg = _load_config(config)

    promoted: List[Any] = []
    demoted: List[Any] = []
    expired: List[Any] = []
    kept: List[Any] = []

    for entry in entries:
        eid = entry["id"]
        score = entry.get("score", 0)
        age = entry.get("last_used_days_ago", 0)
        status = entry.get("status", "candidate")

        # Promotion
        if score >= cfg["excellent_threshold"] and status == "candidate":
            promoted.append(eid)
            continue

        # Expiration (unless already excellent)
        if age > cfg["max_age_days"] and status != "excellent":
            expired.append(eid)
            continue

        # Demotion
        if score < cfg["min_score_to_keep"] and status in ("admitted", "excellent"):
            demoted.append(eid)
            continue

        # Keep unchanged
        kept.append(eid)

    return {
        "promoted": promoted,
        "demoted": demoted,
        "expired": expired,
        "kept": kept,
    }
