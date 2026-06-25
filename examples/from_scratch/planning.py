"""
planning.py
===========

Component #2 of a deep agent: a **planning tool**.

This is the most important part. Just as a person keeps a mental model of a task, a deep
agent writes its plan down and works the list. Laying the steps out is what keeps the
agent on track over a long task — it's the agent drawing its own DAG, one step at a time.

The classic shape is a `write_todos` tool: the agent emits a list of steps, then marks
each one in_progress -> done as it works. Below is a minimal, inspectable version.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Status(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    DONE = "done"


@dataclass
class Todo:
    title: str
    status: Status = Status.PENDING


@dataclass
class TodoList:
    """The agent's living plan. It writes it once, then walks it to completion."""

    items: list[Todo] = field(default_factory=list)

    # --- the "write_todos" tool ------------------------------------------------
    def write_todos(self, titles: list[str]) -> str:
        """Replace the plan with a fresh list of steps."""
        self.items = [Todo(title=t) for t in titles]
        return self.render()

    def start(self, index: int) -> None:
        self.items[index].status = Status.IN_PROGRESS

    def complete(self, index: int) -> None:
        self.items[index].status = Status.DONE

    def all_done(self) -> bool:
        return all(t.status is Status.DONE for t in self.items)

    def render(self) -> str:
        """A human-readable view of the plan, with checkboxes."""
        glyph = {Status.PENDING: "[ ]", Status.IN_PROGRESS: "[~]", Status.DONE: "[x]"}
        lines = [f"{glyph[t.status]} {i + 1}. {t.title}" for i, t in enumerate(self.items)]
        return "\n".join(lines)
