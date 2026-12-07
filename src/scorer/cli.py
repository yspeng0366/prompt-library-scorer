"""Command‑line interface for prompt‑library‑scorer."""

from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from .scoring import score_prompt, is_admitted, is_excellent
from .purify import purify_library
from .report import generate_report
from typing import Any, List, Dict


def _cmd_score(args: argparse.Namespace) -> None:
    result = score_prompt(args.prompt)
    result["admitted"] = is_admitted(result)
    result["excellent"] = is_excellent(result)
    json.dump(result, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")


def _cmd_purify(args: argparse.Namespace) -> None:
    input_path = Path(args.input)
    output_path = Path(args.output)

    with input_path.open(encoding="utf-8") as f:
        entries: List[Dict[str, Any]] = json.load(f)

    # Optional config loading (if provided)
    config: Dict[str, Any] = {}
    if args.config:
        with Path(args.config).open(encoding="utf-8") as cfg_f:
            config = json.load(cfg_f)

    result = purify_library(entries, config=config)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)


def _cmd_report(args: argparse.Namespace) -> None:
    input_path = Path(args.input)
    with input_path.open(encoding="utf-8") as f:
        entries: List[Dict[str, Any]] = json.load(f)

    report_md = generate_report(entries)
    sys.stdout.write(report_md)
    sys.stdout.write("\n")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="prompt-scorer",
        description="Rule‑based prompt library scoring utilities",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # score command
    parser_score = subparsers.add_parser("score", help="Score a single prompt")
    parser_score.add_argument("--prompt", required=True, help="Prompt text to score")
    parser_score.add_argument(
        "--config",
        help="Path to optional JSON config (not used by core scoring)",
    )
    parser_score.set_defaults(func=_cmd_score)

    # purify command
    parser_purify = subparsers.add_parser(
        "purify", help="Run weekly purification on a JSON library file"
    )
    parser_purify.add_argument("--input", required=True, help="Input JSON file")
    parser_purify.add_argument("--output", required=True, help="Output JSON file")
    parser_purify.add_argument(
        "--config", help="Optional JSON config file for thresholds"
    )
    parser_purify.set_defaults(func=_cmd_purify)

    # report command
    parser_report = subparsers.add_parser(
        "report", help="Generate a markdown report from a JSON file"
    )
    parser_report.add_argument("--input", required=True, help="Input JSON file")
    parser_report.set_defaults(func=_cmd_report)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
