# Anatomy of a Deep Agent

> The workflow that an AI writes for itself.

This repo is the runnable companion to the blog post **"A Deep Agent Anatomy"**. It
turns the ideas in the article into small, readable code you can actually run — from a
bare-bones ReAct loop to a deep agent built from scratch with planning, sub-agents, and a
virtual file system.

If you've used ChatGPT, Claude, GitHub Copilot, or Cursor on a complex task, you've
already used a deep agent. This repo shows you what's happening under the hood.

---

## TL;DR

A **shallow agent** is an LLM calling tools in a loop (the ReAct pattern). Great for a
question, a lookup, a single tool call.

A **deep agent** keeps that loop but wraps four things around it:

| Component | What it does | Why it matters |
| --- | --- | --- |
| **Detailed system prompt** | An "operating manual" describing *how* to work, not *what* to do | Keeps behavior consistent across long tasks |
| **Planning tool** | The agent writes its own to-do list / DAG, one step at a time | Keeps the agent on track over many steps |
| **Sub-agents** | On-demand specialists that each do one job well | Keeps context clean and work organized |
| **File system** | A place to store and retrieve work in progress | Gives the agent memory beyond the context window |

The term was coined by **Harrison Chase (LangChain)** in 2025 after noticing ChatGPT,
Claude, and others all converged on these same four ingredients. Deep agents are an
*architectural pattern*, not a product — you can adopt it with LangChain, LlamaIndex,
AutoGPT, or roll your own.

---

## Repo layout

```
deepagent-blog/
├── README.md                       # you are here
├── requirements.txt
├── examples/
│   ├── 01_shallow_agent.py         # the ReAct loop (illustrative)
│   ├── 02_deep_agent.py            # deep agent via the `deepagents` library
│   ├── prompts/
│   │   └── research_instructions.py# the "operating manual" system prompt
│   └── from_scratch/
│       ├── deep_agent.py           # runnable deep agent, no API key needed
│       ├── planning.py             # the write_todos planning tool
│       ├── filesystem.py           # the virtual file system
│       └── subagents.py            # the sub-agent spawner
└── docs/
    ├── four-components.md          # deep dive on each component
    ├── when-to-use.md              # deep vs. shallow vs. plain code
    └── pitfalls.md                 # things to avoid
```

---

## Quickstart

### 1. Run the from-scratch deep agent (no API key required)

The `from_scratch/` example ships with a **mock LLM** so you can watch the architecture
work — planning, sub-agents, and the file system — without spending a cent or setting up
keys.

```bash
python -m examples.from_scratch.deep_agent
```

You'll see the agent write a plan, spawn sub-agents for each step, write intermediate
results to its virtual file system, and assemble a final answer.

### 2. Run the real examples (needs an API key)

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="sk-..."   # or OPENAI_API_KEY, etc.

python examples/01_shallow_agent.py
python examples/02_deep_agent.py
```

---

## The two loops, side by side

### Shallow agent — an LLM calling tools in a loop

```python
while not done:
    step = llm(messages, tools)        # think
    if step.tool_call:
        result = run(step.tool_call)   # act
        messages += [step, result]     # ...and the result piles up in context
    else:
        done, answer = True, step.text
```

This is the **ReAct pattern**. For most jobs it's all you need.

### Deep agent — same loop, more structure

```python
from langchain.chat_models import init_chat_model
from deepagents import create_deep_agent

model = init_chat_model("...")        # any tool-calling model

agent = create_deep_agent(
    model=model,
    tools=[search, fetch_url],            # your tools
    system_prompt=RESEARCH_INSTRUCTIONS,  # the "operating manual"
)
# planning (write_todos), a virtual file system, and sub-agents are built in
result = agent.invoke({"messages": "Brief me on the main players in the EV charging market"})
```

The loop is the same. **The structure around it is the point.**

---

## When should you use one?

The key word is **determinism**.

- **Steps known and fixed at design time?** Don't use a deep agent. Use a normal
  workflow, or just write code. It'll be cheaper, faster, and testable.
- **Project-shaped work you can't pre-script?** (Research across many sources,
  refactoring a large codebase, producing something structured from a long document.)
  That's where deep agents shine.

And keep a **human in the loop** for the high-stakes, irreversible step. The agent gets
you to the edge of the decision — sending the email, deploying to prod, spending real
money — and a person makes the call.

See [docs/when-to-use.md](docs/when-to-use.md) for the full decision guide.

---

## Learn more

- [docs/four-components.md](docs/four-components.md) — what each piece does and how it's wired
- [docs/when-to-use.md](docs/when-to-use.md) — deep vs. shallow vs. plain code
- [docs/pitfalls.md](docs/pitfalls.md) — common mistakes to avoid

## Credits

- Concept & term "deep agent": **Harrison Chase / LangChain (2025)**
- Blog & repo: [Ravi Shah](https://shahravir.github.io) · [LinkedIn](https://www.linkedin.com/) · [GitHub](https://github.com/) · [DEV](https://dev.to/) · [Medium](https://medium.com/)

## License

[MIT](LICENSE)
