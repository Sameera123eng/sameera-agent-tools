"""Tool registry: loads tools.json, lists, searches and looks up tools.

Original code written for sameera-agent-tools. No external dependencies.
"""

from __future__ import annotations

import json
from pathlib import Path

DEFAULT_REGISTRY_PATH = Path(__file__).resolve().parent.parent / "tools.json"

CATEGORIES = ("text", "data", "study", "web-demo")
KINDS = ("local", "demo")


class ToolNotFoundError(KeyError):
    """Raised when a tool id is not in the registry."""


class Registry:
    """An in-memory view over the tools.json catalog."""

    def __init__(self, tools: list[dict]):
        self._tools = list(tools)
        self._by_id = {t["id"]: t for t in self._tools}

    @classmethod
    def load(cls, path: str | Path = DEFAULT_REGISTRY_PATH) -> "Registry":
        path = Path(path)
        with path.open(encoding="utf-8") as f:
            data = json.load(f)
        return cls(data["tools"])

    def list(self, category: str | None = None, kind: str | None = None) -> list[dict]:
        """Return all tools, optionally filtered by category and/or kind."""
        out = self._tools
        if category is not None:
            out = [t for t in out if t["category"] == category]
        if kind is not None:
            out = [t for t in out if t["kind"] == kind]
        return list(out)

    def get(self, tool_id: str) -> dict:
        """Return one tool by id, or raise ToolNotFoundError."""
        try:
            return self._by_id[tool_id]
        except KeyError:
            raise ToolNotFoundError(f"unknown tool: {tool_id}") from None

    def search(self, query: str) -> list[dict]:
        """Case-insensitive substring search over id, names and descriptions."""
        q = query.strip().lower()
        if not q:
            return self.list()
        hits = []
        for tool in self._tools:
            haystack = " ".join(
                str(tool.get(field, ""))
                for field in ("id", "name", "name_ar", "category", "description", "description_ar")
            ).lower()
            if q in haystack:
                hits.append(tool)
        return hits

    def categories(self) -> list[str]:
        """Categories present in the registry, in first-seen order."""
        seen: list[str] = []
        for tool in self._tools:
            if tool["category"] not in seen:
                seen.append(tool["category"])
        return seen


def load_registry(path: str | Path = DEFAULT_REGISTRY_PATH) -> Registry:
    """Convenience wrapper: load the registry from tools.json."""
    return Registry.load(path)
