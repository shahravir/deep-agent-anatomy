# Pitfalls to Avoid

Frameworks make deep agents easy to build. They also make it easy to build them badly.
Watch out for these.

| Pitfall | Why it bites | What to do instead |
| --- | --- | --- |
| **Overcomplicating the workflow** | More branches = more places to get lost | Keep the plan as simple and clear as the task allows |
| **Ignoring error handling** | One failed tool call derails the whole run | Make steps recoverable; retry/repair, then continue |
| **Neglecting performance** | Deep agents are resource-hungry | Monitor cost/latency; refine the plan and sub-agents |
| **Lack of testing** | It's still software | Test the workflow, sub-agents, and error paths |
| **Stale system prompt** | Behavior drifts from reality | Update the "operating manual" as the task evolves |
| **Over-reliance on sub-agents** | Orchestrator loses the thread | Keep oversight and coherence in the main agent |
| **Unmanaged cost** | Long loops + big context = real money | Cap steps, summarize to the file system, prune context |
| **No human oversight** | Agent takes an irreversible step | Put a human in the loop for high-stakes actions |
| **Undocumented workflow** | Nobody can maintain it later | Document steps, decision points, and error handling |
| **Ignoring ethics** | Agent acts against norms/policy | Align behavior with ethical and societal standards |
| **No observability** | You can't see why it did that | Trace decisions, log steps, monitor behavior |

## A note on context

Several pitfalls above share one root cause: **letting everything pile up in the context
window**. The shallow loop appends every tool result to `messages`; over a long task that
becomes expensive and the agent loses the thread. Two of the four components exist mostly
to fight this:

- **Sub-agents** keep noisy intermediate work out of the orchestrator's context.
- **The file system** lets the agent offload results and read them back on demand.

Use them deliberately.
