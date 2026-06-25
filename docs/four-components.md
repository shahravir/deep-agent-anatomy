# The Four Components of a Deep Agent

A shallow agent is an LLM calling tools in a loop (the ReAct pattern). A **deep agent**
keeps that loop but wraps four things around it. Harrison Chase (LangChain) named the
pattern in 2025 after noticing ChatGPT, Claude, and others all converged on the same
four ingredients.

```mermaid
flowchart TD
    U[User task] --> O[Orchestrator loop<br/>think → act → observe]
    O -->|reads| SP[1. Detailed system prompt<br/>the operating manual]
    O -->|writes & walks| PL[2. Planning tool<br/>write_todos]
    O -->|spawns| SA[3. Sub-agents<br/>focused, on-demand]
    O <-->|read / write| FS[4. File system<br/>memory beyond context]
    SA -->|save findings| FS
    O --> A[Final answer]
```

---

## 1. Detailed system prompt

A shallow prompt receives a single instruction — *"What is the weather today?"* — and
returns a single answer. A deep agent instead gets something closer to a **training
manual**: how it works, what "good" looks like, examples of good and bad, and what to do
when it gets stuck.

The key point: describe **how** to do the task, not **what** to do.

> See it in code: [examples/prompts/research_instructions.py](../examples/prompts/research_instructions.py)

---

## 2. Planning tool

This is the most crucial part. Just as a person keeps a mental model of the task, a deep
agent uses a planning tool to break the work into smaller, manageable steps. It works
purely because **laying the steps out keeps the agent on track over a long task** — the
agent is drawing its own DAG, one step at a time.

An agent that writes:

```
1. outline the sections
2. research each one
3. draft
4. fact-check
5. tighten
```

…and then works down the list doesn't lose the thread halfway through.

> See it in code: [examples/from_scratch/planning.py](../examples/from_scratch/planning.py)

---

## 3. Sub-agents

The orchestrator spawns sub-agents to handle specific steps in its workflow. They're
created **on demand** and each is focused on doing one thing very well. This keeps the
deep agent organized and efficient — it delegates rather than trying to hold everything
itself — and it keeps each sub-task's noisy intermediate work out of the orchestrator's
context window.

> See it in code: [examples/from_scratch/subagents.py](../examples/from_scratch/subagents.py)

---

## 4. File system

A deep agent needs a way to store and retrieve information as it works. This could be an
in-memory structure, a database, or a real file system. The point is that the agent can
keep track of what it has done, what's next, and any data it gathered — **memory beyond
the context window**.

> See it in code: [examples/from_scratch/filesystem.py](../examples/from_scratch/filesystem.py)

---

## Seeing all four together

The runnable [examples/from_scratch/deep_agent.py](../examples/from_scratch/deep_agent.py)
wires all four into one orchestrator and narrates each phase as it runs — no API key
required:

```bash
python -m examples.from_scratch.deep_agent
```
