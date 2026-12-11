"""Minimal support workmate agent used in the MCP demo."""

from dataclasses import dataclass, field
from pathlib import Path

PROMPT_PATH = Path("prompts/support_agent.md")


@dataclass
class AgentResponse:
    text: str
    used_tools: list[str] = field(default_factory=list)


def load_prompt() -> str:
    return PROMPT_PATH.read_text(encoding="utf-8")


def run_agent(user_message: str) -> AgentResponse:
    prompt = load_prompt()
    return AgentResponse(
        text=(
            f"Prompt loaded ({len(prompt)} chars). "
            f"Draft answer for: {user_message}"
        ),
        used_tools=["github", "braintrust"],
    )
