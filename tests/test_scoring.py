import pytest
from scorer.scoring import score_prompt, is_admitted, is_excellent

def test_dimension_caps():
    # Build a prompt that hits every keyword once (max 5 matches per dimension)
    prompt = "cat bright portrait 10 cm {placeholder} /"
    scores = score_prompt(prompt)
    assert scores["subject"] <= 25
    assert scores["visual"] <= 25
    assert scores["style"] <= 20
    assert scores["detail"] <= 20
    assert scores["reusability"] <= 10

def test_empty_prompt():
    scores = score_prompt("")
    assert scores["total"] == 0
    for key in ["subject", "visual", "style", "detail", "reusability"]:
        assert scores[key] == 0

def test_whitespace_prompt():
    scores = score_prompt("   \n\t")
    assert scores["total"] == 0

def test_short_prompt_low_score():
    scores = score_prompt("cat")
    # Only subject keyword, should be low total
    assert scores["total"] < 30

def test_rich_prompt_high_score():
    # Hits all five dimensions hard: 5 subject keywords, 5 visual,
    # 4 style, 4 detail patterns, placeholder + slash -> total 100.
    prompt = ("a colorful bright vivid shiny soft cat dog portrait scene landscape, "
              "abstract realistic style, 10 cm tall, 5 kg, 3 ft wide, 2 seconds, "
              "{character_name} / variant")
    scores = score_prompt(prompt)
    # Expect high total but not exceed 100
    assert scores["total"] > 80
    assert scores["total"] <= 100

def test_determinism():
    prompt = "dog bright landscape 5 kg {name}"
    first = score_prompt(prompt)
    second = score_prompt(prompt)
    assert first == second

def test_admit_boundary():
    # total 79 -> not admitted
    low = {"total": 79}
    assert not is_admitted(low, admit_threshold=80)
    # total 80 -> admitted
    ok = {"total": 80}
    assert is_admitted(ok, admit_threshold=80)

def test_excellent_boundary():
    # total 89 -> not excellent
    low = {"total": 89}
    assert not is_excellent(low, excellent_threshold=90)
    # total 90 -> excellent
    ok = {"total": 90}
    assert is_excellent(ok, excellent_threshold=90)

def test_dimension_never_exceeds_max():
    prompt = "cat dog person animal scene vehicle nature " \
             "bright dark colorful vivid shiny soft " \
             "portrait landscape abstract realistic " \
             "10 cm 5 kg 3 ft 2 seconds " \
             "{placeholder} / variant"
    scores = score_prompt(prompt)
    assert scores["subject"] == 25
    assert scores["visual"] == 25
    assert scores["style"] == 20
    assert scores["detail"] == 20
    assert scores["reusability"] == 10

def test_total_is_sum_of_dimensions():
    prompt = "cat bright portrait 10 cm {x}"
    scores = score_prompt(prompt)
    total = sum(
        scores[k] for k in ["subject", "visual", "style", "detail", "reusability"]
    )
    assert total == scores["total"]

def test_score_returns_all_keys():
    scores = score_prompt("a bright cat, 10 cm, {name}")
    assert set(scores) == {"subject", "visual", "style", "detail", "reusability", "total"}
    assert all(isinstance(v, int) for v in scores.values())

def test_admit_custom_threshold():
    # Custom threshold overrides the default 80.
    assert is_admitted({"total": 50}, admit_threshold=50)
    assert not is_admitted({"total": 49}, admit_threshold=50)
    assert is_excellent({"total": 95}, excellent_threshold=95)
    assert not is_excellent({"total": 94}, excellent_threshold=95)
