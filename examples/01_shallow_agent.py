"""
01_shallow_agent.py
===================

A "shallow" agent: an LLM calling tools in a loop. This is the ReAct pattern.

For most jobs — a question, a lookup, a single tool call — this is all you need.
Notice what happens to `messages`: every tool result piles up in the context window.
That is fine for a few steps. Over a long, project-shaped task it becomes the problem
that deep agents (planning + sub-agents + a file system) are designed to solve.

Run it:
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY="sk-..."
    python examples/01_shallow_agent.py

If you don't have a key, read `examples/from_scratch/deep_agent.py` instead — it runs
the same idea with a mock LLM and needs no key.
"""

from __future__ import annotations

import json
import os

# ---------------------------------------------------------------------------
# Tools: plain Python functions the model is allowed to call.
# ---------------------------------------------------------------------------

def search(query: str) -> str:
    """Pretend to search the web. Replace with a real API (Tavily, Bing, ...)."""
    return f"(stub) top results for: {query!r}"


def fetch_url(url: str) -> str:
    """Pretend to fetch a page. Replace with httpx/requests + readability."""
    return f"(stub) cleaned text content of {url}"


TOOLS = {
    "search": search,
    "fetch_url": fetch_url,
}

TOOL_SCHEMAS = [
    {
        "name": "search",
        "description": "Search the web for a query string.",
        "input_schema": {
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"],
        },
    },
    {
        "name": "fetch_url",
        "description": "Fetch and clean the text of a single URL.",
        "input_schema": {
            "type": "object",
            "properties": {"url": {"type": "string"}},
            "required": ["url"],
        },
    },
]


# ---------------------------------------------------------------------------
# The loop. This is the entire shallow agent.
# ---------------------------------------------------------------------------

def run_shallow_agent(question: str, max_steps: int = 8) -> str:
    """Think -> act -> observe, until the model stops calling tools."""
    from anthropic import Anthropic  # imported lazily so the file reads without the dep

    client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    messages = [{"role": "user", "content": question}]

    for step in range(max_steps):
        # 1. THINK
        response = client.messages.create(
            model="claude-3-5-sonnet-latest",
            max_tokens=1024,
            tools=TOOL_SCHEMAS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        # 2. Did the model ask to ACT?
        tool_uses = [b for b in response.content if b.type == "tool_use"]
        if not tool_uses:
            # No tool call -> the model gave its final answer.
            return "".join(b.text for b in response.content if b.type == "text")

        # 3. ACT and feed the result back. (This is where context piles up.)
        results = []
        for call in tool_uses:
            output = TOOLS[call.name](**call.input)
            results.append(
                {
                    "type": "tool_result",
                    "tool_use_id": call.id,
                    "content": json.dumps(output),
                }
            )
        messages.append({"role": "user", "content": results})

    return "Stopped: hit the step limit without a final answer."


if __name__ == "__main__":
    if "ANTHROPIC_API_KEY" not in os.environ:
        raise SystemExit(
            "Set ANTHROPIC_API_KEY to run this example, or read "
            "examples/from_scratch/deep_agent.py for a no-key version."
        )
    answer = run_shallow_agent("What is the capital of France, and its population?")
    print(answer)
