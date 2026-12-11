"""Tests for the tool registry (tools.json loading, list/search/get)."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from samira_tools.registry import Registry, ToolNotFoundError, load_registry  # noqa: E402


class TestRegistry(unittest.TestCase):
    def setUp(self):
        self.registry = load_registry()

    def test_exactly_twelve_tools(self):
        self.assertEqual(len(self.registry.list()), 12)

    def test_category_counts(self):
        counts = {}
        for tool in self.registry.list():
            counts[tool["category"]] = counts.get(tool["category"], 0) + 1
        self.assertEqual(counts, {"text": 3, "data": 3, "study": 3, "web-demo": 3})

    def test_kind_counts(self):
        kinds = [t["kind"] for t in self.registry.list()]
        self.assertEqual(kinds.count("local"), 9)
        self.assertEqual(kinds.count("demo"), 3)

    def test_every_tool_has_required_fields(self):
        required = {"id", "name", "name_ar", "category", "description",
                    "description_ar", "kind", "inputs", "example"}
        for tool in self.registry.list():
            self.assertTrue(required <= set(tool), f"missing fields in {tool['id']}")
            self.assertIn(tool["category"], ("text", "data", "study", "web-demo"))
            self.assertIn(tool["kind"], ("local", "demo"))

    def test_ids_unique(self):
        ids = [t["id"] for t in self.registry.list()]
        self.assertEqual(len(ids), len(set(ids)))

    def test_tools_json_is_valid_and_matches(self):
        path = Path(__file__).resolve().parent.parent / "tools.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(len(data["tools"]), 12)

    def test_get_known_tool(self):
        tool = self.registry.get("word_count")
        self.assertEqual(tool["name"], "Word Counter")

    def test_get_unknown_tool_raises(self):
        with self.assertRaises(ToolNotFoundError):
            self.registry.get("does_not_exist")

    def test_search_by_english(self):
        hits = self.registry.search("json")
        self.assertEqual({t["id"] for t in hits}, {"json_pretty", "json_flatten"})

    def test_search_by_arabic(self):
        hits = self.registry.search("بطاقات")
        self.assertEqual([t["id"] for t in hits], ["flashcard_maker"])

    def test_search_empty_returns_all(self):
        self.assertEqual(len(self.registry.search("  ")), 12)

    def test_list_filter_by_category(self):
        self.assertEqual(len(self.registry.list(category="study")), 3)

    def test_list_filter_by_kind(self):
        self.assertEqual(len(self.registry.list(kind="demo")), 3)

    def test_demo_tools_marked_demo_in_description(self):
        for tool in self.registry.list(kind="demo"):
            self.assertIn("DEMO", tool["description"])


if __name__ == "__main__":
    unittest.main()
