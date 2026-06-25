"""
02_deep_agent.py
================

A deep agent in ~10 lines, using LangChain's `deepagents` library.

The loop is the same ReAct loop as the shallow agent. The difference is everything
wrapped *around* it, which `create_deep_agent` gives you for free:

  - a detailed system prompt (we pass `RESEARCH_INSTRUCTIONS`)
  - a planning tool (`write_todos`)         -- built in
  - a virtual file system                   -- built in
  - sub-agents                              -- built in

You supply the model, your tools, and the "operating manual". That's it.

Run it:
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY="sk-..."
    python examples/02_deep_agent.py
"""

from __future__ import annotations

import os

from examples.prompts.research_instructions import RESEARCH_INSTRUCTIONS


# ---------------------------------------------------------------------------
# The same two tools the shallow agent used. Swap the stubs for real APIs.
# ---------------------------------------------------------------------------

def search(query: str) -> str:
    """Search the web for a query string."""
    return f"(stub) top results for: {query!r}"


def fetch_url(url: str) -> str:
    """Fetch and clean the text of a single URL."""
    return f"(stub) cleaned text content of {url}"


def build_agent():
    """Create the deep agent. Imports are lazy so the file reads without the deps."""
    from langchain.chat_models import init_chat_model
    from deepagents import create_deep_agent

    model = init_chat_model("anthropic:claude-3-5-sonnet-latest")

    return create_deep_agent(
        model=model,
        tools=[search, fetch_url],            # your tools
        system_prompt=RESEARCH_INSTRUCTIONS,  # the "operating manual"
    )


if __name__ == "__main__":
    if "ANTHROPIC_API_KEY" not in os.environ:
        raise SystemExit(
            "Set ANTHROPIC_API_KEY to run this example, or read/run "
            "examples/from_scratch/deep_agent.py for a no-key version."
        )

    agent = build_agent()
    result = agent.invoke(
        {"messages": "Brief me on the main players in the EV charging market"}
    )

    # `result["messages"]` holds the full transcript; the last message is the briefing.
    final = result["messages"][-1]
    print(getattr(final, "content", final))
