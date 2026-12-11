"""Minimal support workmate agent used in the MCP demo."""

from dataclasses import dataclass, field
from pathlib import Path

PROMPT_PATH = Path("prompts/support_agent.md")


@dataclass
class AgentResponse:
    text: str
    verdict: str
    used_tools: list[str] = field(default_factory=list)


def load_prompt() -> str:
    return PROMPT_PATH.read_text(encoding="utf-8")


def decide_verdict(user_message: str) -> str:
    lowered = user_message.lower()
    if "drop" in lowered or "fail" in lowered or "red" in lowered:
        return "REQUEST CHANGES"
    return "MERGE"


def run_agent(user_message: str) -> AgentResponse:
    prompt = load_prompt()
    verdict = decide_verdict(user_message)
    return AgentResponse(
        text=(
            f"Prompt loaded ({len(prompt)} chars). "
            f"Draft answer for: {user_message} "
            f"VERDICT: {verdict}"
        ),
        verdict=verdict,
        used_tools=["github", "braintrust"],
    )
