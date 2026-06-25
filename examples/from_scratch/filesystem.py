"""
filesystem.py
=============

Component #4 of a deep agent: a **file system**.

A deep agent needs somewhere to put work in progress so it doesn't have to keep
everything in the conversation (the context window). It can be a real directory, a
database, or — as here — a simple in-memory store. The point is the same: the agent
can write a result, forget the details, and read it back later.

This is a *virtual* file system: a dict of path -> contents, with a tiny API that
mirrors the file operations a real agent would use.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class VirtualFileSystem:
    """An in-memory, dict-backed file system the agent reads from and writes to."""

    _files: dict[str, str] = field(default_factory=dict)

    def write(self, path: str, content: str) -> str:
        """Create or overwrite a file. Returns a short confirmation."""
        self._files[path] = content
        return f"wrote {len(content)} chars to '{path}'"

    def read(self, path: str) -> str:
        """Read a file. Raises if it doesn't exist."""
        if path not in self._files:
            raise FileNotFoundError(f"no such file: '{path}'")
        return self._files[path]

    def ls(self) -> list[str]:
        """List all file paths, sorted."""
        return sorted(self._files)

    def delete(self, path: str) -> str:
        """Remove a file if present."""
        self._files.pop(path, None)
        return f"deleted '{path}'"

    def __contains__(self, path: str) -> bool:
        return path in self._files
