"""
deep_agent.py
=============

A deep agent built from scratch — and runnable with **no API key**.

It wires the four components together so you can watch them work:

    1. a detailed system prompt   -> SYSTEM_PROMPT (below)
    2. a planning tool            -> planning.TodoList.write_todos
    3. sub-agents                 -> subagents.spawn_subagent
    4. a file system              -> filesystem.VirtualFileSystem

The "thinking" steps that a real LLM would do are replaced by a small, deterministic
`mock_llm_plan` so the demo runs offline. Everything else — the orchestration loop, the
plan, the sub-agents, the file system — is exactly the shape a real deep agent uses.

Run it:
    python -m examples.from_scratch.deep_agent
"""

from __future__ import annotations

from examples.from_scratch.filesystem import VirtualFileSystem
from examples.from_scratch.planning import TodoList
from examples.from_scratch.subagents import spawn_subagent


# --- Component #1: the detailed system prompt ---------------------------------
SYSTEM_PROMPT = """\
You are a research orchestrator. Break the question into sub-topics, research each one
with a sub-agent, save findings to the file system, then assemble a sourced briefing.
Describe HOW to work; never take an irreversible action without a human.
"""


# --- A stand-in "search" tool (swap for a real API) ---------------------------
def search(query: str) -> str:
    """Pretend to search the web. Deterministic so the demo is reproducible."""
    return f"Key facts about {query}: [fact A], [fact B], [fact C]."


# --- The mock LLM: the only thing standing in for a real model ----------------
def mock_llm_plan(question: str) -> list[str]:
    """
    A real deep agent asks the LLM to decompose the task. Here we fake that step with
    a fixed decomposition so the example runs without a model or key.
    """
    return [
        f"Define the scope of: {question}",
        "Identify the major players",
        "Gather recent developments",
        "Summarize the competitive landscape",
    ]


class DeepAgent:
    """The orchestrator. Keeps the ReAct loop, wraps structure around it."""

    def __init__(self, system_prompt: str, search_tool) -> None:
        self.system_prompt = system_prompt
        self.search = search_tool
        self.plan = TodoList()          # component #2
        self.fs = VirtualFileSystem()   # component #4

    def invoke(self, question: str) -> str:
        print("=" * 70)
        print("DEEP AGENT — system prompt (component #1):")
        print(self.system_prompt.strip())
        print("=" * 70)

        # 1. PLAN -- the agent writes its own to-do list (component #2)
        steps = mock_llm_plan(question)
        self.plan.write_todos(steps)
        print("\nPLAN (write_todos):")
        print(self.plan.render())

        # 2. EXECUTE -- walk the plan, delegating each step to a sub-agent
        for i, todo in enumerate(self.plan.items):
            self.plan.start(i)
            print(f"\n--- step {i + 1}: {todo.title}")
            print(self.plan.render())

            # component #3: spawn a focused sub-agent for this step
            sub = spawn_subagent(topic=todo.title, search=self.search)
            result = sub.run()
            print(f"    sub-agent returned: {result.finding}")

            # component #4: save the finding to the file system, not the context
            path = f"findings/step_{i + 1}.md"
            print("   ", self.fs.write(path, result.finding))

            self.plan.complete(i)

        print("\nPLAN COMPLETE:")
        print(self.plan.render())

        # 3. ASSEMBLE -- read findings back in and produce the final briefing
        print("\nFILE SYSTEM contents:", self.fs.ls())
        sections = [self.fs.read(p) for p in self.fs.ls()]
        briefing = self._assemble(question, sections)

        print("\n" + "=" * 70)
        print("FINAL BRIEFING:")
        print(briefing)
        print("=" * 70)
        return briefing

    def _assemble(self, question: str, sections: list[str]) -> str:
        """Stand-in for the LLM 'write the final draft from your notes' step."""
        body = "\n".join(f"- {s}" for s in sections)
        return f"Briefing for: {question}\n{body}"


def main() -> None:
    agent = DeepAgent(system_prompt=SYSTEM_PROMPT, search_tool=search)
    agent.invoke("the main players in the EV charging market")


if __name__ == "__main__":
    main()
