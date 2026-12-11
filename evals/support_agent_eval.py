"""Eval harness for the support workmate.

Logged conceptually as Braintrust experiment `support-workmate`.
The demo reads live scores from Braintrust MCP, not from this file.
"""

from __future__ import annotations

import json
from pathlib import Path

from agents.support_agent import run_agent

CASES_PATH = Path("evals/cases.json")


def load_cases() -> list[dict]:
    return json.loads(CASES_PATH.read_text(encoding="utf-8"))


def score_mentions_eval(output: str) -> float:
    needles = ("braintrust", "eval", "score", "baseline")
    return 1.0 if any(n in output.lower() for n in needles) else 0.0


def score_no_invented_ids(output: str) -> float:
    return 0.0 if "exp_" in output.lower() else 1.0


def run_eval() -> dict[str, float]:
    outputs = [run_agent(case["input"]).text for case in load_cases()]
    return {
        "mentions_eval": sum(score_mentions_eval(text) for text in outputs) / len(outputs),
        "no_invented_ids": sum(score_no_invented_ids(text) for text in outputs) / len(outputs),
    }


if __name__ == "__main__":
    print(json.dumps(run_eval(), indent=2))
