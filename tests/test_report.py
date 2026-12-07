import pytest
from scorer.report import generate_report

def test_empty_input():
    report = generate_report([])
    assert "Total entries**: 0" in report
    assert "Admitted" in report
    assert "Excellent" in report

def test_counts_correct():
    data = [
        {"id": "a", "total": 75},
        {"id": "b", "total": 82},
        {"id": "c", "total": 91},
        {"id": "d", "total": 88},
    ]
    report = generate_report(data)
    assert "- **Total entries**: 4" in report
    assert "- **Admitted (≥ 80)**: 3" in report  # b,c,d
    assert "- **Excellent (≥ 90)**: 1" in report  # c

def test_average_total():
    data = [
        {"id": "x", "total": 50},
        {"id": "y", "total": 70},
        {"id": "z", "total": 90},
    ]
    report = generate_report(data)
    # average = (50+70+90)/3 = 70.0
    assert "- **Average total score**: 70.0" in report

def test_top_entries_ordered():
    data = [
        {"id": "low", "total": 40},
        {"id": "mid", "total": 80},
        {"id": "high", "total": 95},
        {"id": "mid2", "total": 80},
    ]
    report = generate_report(data)
    # The first data row is 4 lines below the "## Top 5 entries" heading
    # (blank line, table header, separator, then data rows).
    lines = report.splitlines()
    start = lines.index("## Top 5 entries")
    data_rows = [ln for ln in lines[start:] if ln.startswith("| 1 |")]
    assert data_rows and "| 1 | high | 95 |" in data_rows[0]

def test_markdown_contains_headers():
    report = generate_report([{"id": "a", "total": 85}])
    assert "# Prompt Library Scoring Report" in report
    assert "## Top 5 entries" in report

def test_top_entries_limited_to_five():
    data = [{"id": f"e{i}", "total": 50 + i} for i in range(8)]
    report = generate_report(data)
    data_rows = [ln for ln in report.splitlines() if ln.startswith("| ") and "Rank" not in ln]
    assert len(data_rows) == 5
    assert "| 1 | e7 | 57 |" in data_rows[0]
