"""Generate a simple markdown summary report."""

from __future__ import annotations
from typing import List, Dict, Any
import statistics


def generate_report(scores_or_entries: List[Dict[str, Any]]) -> str:
    """Return a markdown report summarising a collection of scored entries.

    The function expects a list where each element contains at least:
    ``id`` (optional) and ``total`` (int) or a full score dict with a ``total``
    key.  No file I/O is performed.

    Parameters
    ----------
    scores_or_entries:
        List of dictionaries representing scored prompts or library entries.

    Returns
    -------
    str
        Markdown formatted summary.
    """
    total_count = len(scores_or_entries)

    admitted = sum(
        1
        for e in scores_or_entries
        if e.get("total", 0) >= 80
    )
    excellent = sum(
        1
        for e in scores_or_entries
        if e.get("total", 0) >= 90
    )
    averages = [e.get("total", 0) for e in scores_or_entries]
    avg_total = round(float(statistics.mean(averages)), 2) if averages else 0.0

    # Top 5 entries by total score
    top_entries = sorted(
        scores_or_entries,
        key=lambda x: x.get("total", 0),
        reverse=True,
    )[:5]

    lines = [
        "# Prompt Library Scoring Report",
        "",
        f"- **Total entries**: {total_count}",
        f"- **Admitted (≥ 80)**: {admitted}",
        f"- **Excellent (≥ 90)**: {excellent}",
        f"- **Average total score**: {avg_total}",
        "",
        "## Top 5 entries",
        "",
        "| Rank | ID | Score |",
        "|------|----|-------|",
    ]

    for idx, entry in enumerate(top_entries, start=1):
        eid = entry.get("id", f"entry_{idx}")
        score = entry.get("total", 0)
        lines.append(f"| {idx} | {eid} | {score} |")

    lines.append("")
    return "\n".join(lines)
