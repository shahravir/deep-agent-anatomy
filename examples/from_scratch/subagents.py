"""
subagents.py
============

Component #3 of a deep agent: **sub-agents**.

The orchestrator spawns sub-agents to handle specific steps in its workflow. They're
created on demand and each does one thing well. This keeps the main agent organized and,
crucially, keeps each sub-task's noisy intermediate work *out* of the orchestrator's
context — the sub-agent does the digging and hands back only a clean result.

Here a sub-agent is a tiny focused worker: give it a topic and a tool, it gathers and
condenses, then returns a short finding. In a real deep agent each sub-agent would be a
full LLM loop with its own (narrow) prompt and its own slice of the file system.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass


@dataclass
class SubAgentResult:
    topic: str
    finding: str


@dataclass
class SubAgent:
    """A focused worker spawned for a single sub-task."""

    topic: str
    search: Callable[[str], str]

    def run(self) -> SubAgentResult:
        """Do the one job: research the topic and condense it to a finding."""
        raw = self.search(self.topic)
        finding = self._condense(raw)
        return SubAgentResult(topic=self.topic, finding=finding)

    def _condense(self, raw: str) -> str:
        """Stand-in for the LLM 'summarize what you found' step."""
        return f"{raw.strip()} (condensed by sub-agent for '{self.topic}')"


def spawn_subagent(topic: str, search: Callable[[str], str]) -> SubAgent:
    """On-demand factory. The orchestrator calls this per plan step."""
    return SubAgent(topic=topic, search=search)
