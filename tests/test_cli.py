"""CLI smoke tests: score / report via ``python -m scorer``."""

import json
import os
import subprocess
import sys

SRC = os.path.join(os.path.dirname(__file__), "..", "src")
ENV = dict(os.environ, PYTHONPATH=os.path.abspath(SRC))


def _run(*args):
    return subprocess.run(
        [sys.executable, "-m", "scorer", *args],
        capture_output=True, text=True, env=ENV, timeout=30,
    )


def test_cli_score_outputs_json():
    proc = _run("score", "--prompt", "a bright cat, 10 cm, {name}")
    assert proc.returncode == 0, proc.stderr
    data = json.loads(proc.stdout)
    assert data["total"] >= 0
    assert data["total"] <= 100
    assert "admitted" in data and "excellent" in data


def test_cli_score_empty_prompt_zero():
    proc = _run("score", "--prompt", "   ")
    assert proc.returncode == 0, proc.stderr
    data = json.loads(proc.stdout)
    assert data["total"] == 0
    assert data["admitted"] is False
