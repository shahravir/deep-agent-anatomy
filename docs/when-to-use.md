# When to Use a Deep Agent (and When Not To)

The key word is **determinism**.

If the task is well defined, with known steps at design time and expected outcomes, and
it doesn't need re-planning along the way — a shallow agent is good enough. In fact,
reach for a **traditional orchestration workflow**, or just write code. It'll be cheaper,
faster, and you can actually test it.

Deep agents are best for work that is complex, dynamic, and needs adaptability. The cost:
they're slower, more expensive, and don't always produce 100% deterministic results.

```mermaid
flowchart TD
    Q{Are the steps knowable<br/>and fixed at design time?} -->|Yes| W[Use a normal workflow<br/>or just write code]
    Q -->|No| R{Is it project-shaped?<br/>research / refactor / long-doc}
    R -->|Yes| D[Use a deep agent]
    R -->|No| W
    D --> H{High-stakes or<br/>irreversible step?}
    H -->|Yes| HL[Keep a human in the loop<br/>for that step]
    H -->|No| GO[Let the agent run]
```

## Use a deep agent when…

…the work is genuinely project-shaped and you can't pre-script it:

- Researching and writing something from many sources
- Refactoring a large codebase
- Working through a long document to produce something structured
- Planning anything with a lot of moving parts that shift as you go

## Don't use a deep agent when…

…the steps are knowable and fixed. Use a normal workflow or plain code. It'll be cheaper,
faster, and testable.

## Keep a human in the loop

Use a deep agent to do the legwork **underneath** a decision or action. Don't let it take
the high-stakes, irreversible step on its own.

Sending the email, deploying to production, spending real money, making a call someone is
accountable for — that's where a human goes in the loop.

> **The agent gets you to the edge of the decision. A person makes it.**
