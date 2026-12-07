import copy
import pytest
from scorer.purify import purify_library

def make_entry(eid, score, age, status):
    return {"id": eid, "score": score, "last_used_days_ago": age, "status": status}

def test_promote_candidate_to_excellent():
    entries = [make_entry("e1", 92, 10, "candidate")]
    result = purify_library(entries)
    assert result["promoted"] == ["e1"]
    assert result["demoted"] == []
    assert result["expired"] == []
    assert result["kept"] == []

def test_no_promotion_below_threshold():
    entries = [make_entry("e2", 89, 5, "candidate")]
    result = purify_library(entries)
    assert result["promoted"] == []
    assert result["kept"] == ["e2"]

def test_demote_admitted_low_score():
    entries = [make_entry("e3", 59, 20, "admitted")]
    result = purify_library(entries)
    assert result["demoted"] == ["e3"]
    assert result["kept"] == []

def test_no_demote_at_min_keep():
    entries = [make_entry("e4", 60, 15, "admitted")]
    result = purify_library(entries)
    assert result["demoted"] == []
    assert result["kept"] == ["e4"]

def test_expire_old_entry():
    entries = [make_entry("e5", 70, 91, "admitted")]
    result = purify_library(entries)
    assert result["expired"] == ["e5"]
    assert result["kept"] == []

def test_excellent_never_expires():
    entries = [make_entry("e6", 95, 200, "excellent")]
    result = purify_library(entries)
    assert result["expired"] == []
    assert result["kept"] == ["e6"]

def test_empty_library():
    result = purify_library([])
    assert result["promoted"] == []
    assert result["demoted"] == []
    assert result["expired"] == []
    assert result["kept"] == []

def test_input_is_not_mutated():
    entries = [make_entry("e7", 85, 10, "candidate")]
    copy_entries = copy.deepcopy(entries)
    _ = purify_library(entries)
    assert entries == copy_entries

def test_promote_boundary_exactly_90():
    # Score exactly at the excellent threshold promotes.
    entries = [make_entry("e8", 90, 10, "candidate")]
    result = purify_library(entries)
    assert result["promoted"] == ["e8"]

def test_expire_boundary_exactly_90_days():
    # Age exactly at max_age_days does NOT expire (only strictly older).
    entries = [make_entry("e9", 70, 90, "admitted")]
    result = purify_library(entries)
    assert result["expired"] == []
    assert result["kept"] == ["e9"]

def test_mixed_library_all_buckets():
    entries = [
        make_entry("p1", 95, 5, "candidate"),    # promoted
        make_entry("d1", 50, 5, "admitted"),     # demoted
        make_entry("x1", 70, 100, "admitted"),   # expired
        make_entry("k1", 85, 10, "admitted"),    # kept
    ]
    result = purify_library(entries)
    assert result["promoted"] == ["p1"]
    assert result["demoted"] == ["d1"]
    assert result["expired"] == ["x1"]
    assert result["kept"] == ["k1"]
