# prompt-library-scorer
**A lightweight, rule‑based prompt library scorer – zero LLM calls.**  
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT) [![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/) [![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)](##)

## Overview
`prompt-library-scorer` provides a **pure‑Python, rule‑based scoring engine** for prompt libraries.  
It evaluates a prompt on **five dimensions** (subject, visual, style, detail, reusability) with a **total of 100 points**.  

* **≥ 80** – admitted to the library  
* **≥ 90** – marked as *excellent*  

A **weekly purification scan** automatically promotes qualifying entries and demotes/expires stale or low‑scoring ones. The implementation is a **shell** – it contains placeholder interfaces, no real data, no external services, and no LLM calls.

### How it differs from similar projects
| Project | Mechanism | `prompt-library-scorer` |
|---------|-----------|------------------------|
| **ahnaf‑lab/contextrot** | Measures degradation of retrieval/QA prompts as context grows; evaluation‑oriented and relies on external data. | Pure local rule‑based rubric, no context‑growth analysis, **zero external calls**. |
| **RitikPatill/llm‑eval‑harness‑lite** | General harness that *calls an LLM* to run evaluations. | **Zero LLM calls** – scoring is deterministic, based only on static heuristics. |

Our project is distinct because it **does not invoke any language model**, uses a **fixed five‑dimension rubric**, and includes **automatic weekly purification** of the prompt library.

## Features
- Deterministic, rule‑based scoring (no network, no model).
- Five‑dimension rubric (subject 25, visual 25, style 20, detail 20, reusability 10).
- Admission & excellence thresholds (default 80 / 90, configurable).
- Weekly purification logic (promote, demote, expire).
- Tiny footprint: pure Python, no third‑party dependencies.
- Simple CLI for scoring, purification, and reporting.

## Quickstart
```bash
# Install the package in editable mode
pip install -e .

# Score a single prompt
python -m scorer score --prompt "a cat sitting on a windowsill"

# Run a purification scan (expects a JSON file of entries)
python -m scorer purify --input library.json --output purified.json

# Generate a markdown report from a JSON file
python -m scorer report --input library.json
```

## Configuration (example)
```yaml
# config.yaml (copy from config.example.yaml)
admit_threshold: 80          # example – minimum total score to be admitted
excellent_threshold: 90     # example – minimum total score to be marked excellent
purification_interval: weekly
max_age_days: 90             # example – entries older than this may be expired
min_score_to_keep: 60        # example – entries below this are candidates for demotion
weights:
  subject: 25
  visual: 25
  style: 20
  detail: 20
  reusability: 10
```
All numbers are **example values**; adjust to fit your workflow.

## API Overview
| Module | Exported Function | Purpose |
|--------|-------------------|---------|
| `scorer.scoring` | `score_prompt(prompt: str) -> dict` | Returns per‑dimension scores and total. |
|                | `is_admitted(score_dict: dict, admit_threshold: int = 80) -> bool` | Checks admission. |
|                | `is_excellent(score_dict: dict, excellent_threshold: int = 90) -> bool` | Checks excellence. |
| `scorer.purify` | `purify_library(entries: list, now: int = None, config: dict = None) -> dict` | Performs weekly promotion/demotion/expiration. |
| `scorer.report` | `generate_report(scores_or_entries: list) -> str` | Markdown summary of a collection. |
| `scorer.cli`   | `main()` | Console entry point (`prompt-scorer`). |

## Project Structure
```
prompt-library-scorer/
├─ src/
│  └─ scorer/
│     ├─ __init__.py
│     ├─ __main__.py
│     ├─ scoring.py
│     ├─ purify.py
│     ├─ report.py
│     └─ cli.py
├─ tests/
│  ├─ test_scoring.py
│  ├─ test_purify.py
│  ├─ test_report.py
│  └─ test_cli.py
├─ config.example.yaml
├─ pyproject.toml
├─ LICENSE
└─ README.md
```

## Contributing
Contributions are welcome! Please:
1. Fork the repo.
2. Create a feature branch.
3. Add/modify code **without** introducing external dependencies or network calls.
4. Write unit tests (see `tests/` for style).
5. Submit a pull request.

## License
MIT © prompt‑library‑scorer contributors (2026)

## Scope / What This Shell Is **NOT**
- It is **not** a hosted service or API server.
- It does **not** perform any LLM inference or external API calls.
- It contains **placeholder** data structures only; real prompt libraries must be supplied by the user.
- It is **not** a production‑grade evaluation framework – it is a minimal, deterministic scaffold for building rule‑based scoring pipelines.

---

**中文简要说明**  
`prompt-library-scorer` 是一个纯本地规则评分工具，采用五维度 100 分制，无需调用任何大型语言模型。通过每周的清理扫描自动提升、降级或过期库内条目，适合作为提示库管理的轻量脚手架。
