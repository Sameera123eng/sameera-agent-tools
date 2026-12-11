"""Tests for the 9 local tools and the 3 demo stubs."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from samira_tools.demo_tools import DEMO_TOOLS  # noqa: E402
from samira_tools.local_tools import LOCAL_TOOLS  # noqa: E402


class TestLocalTools(unittest.TestCase):
    def test_nine_local_tools(self):
        self.assertEqual(len(LOCAL_TOOLS), 9)

    def test_word_count(self):
        result = LOCAL_TOOLS["word_count"]({"text": "Hello world. This is Sameera."})
        self.assertEqual(result["words"], 5)
        self.assertEqual(result["sentences"], 2)
        self.assertEqual(result["characters"], 29)

    def test_slugify(self):
        self.assertEqual(LOCAL_TOOLS["slugify"]({"text": "My First Project 2026!"})["slug"],
                         "my-first-project-2026")
        self.assertEqual(LOCAL_TOOLS["slugify"]({"text": "  Hello   World  "})["slug"],
                         "hello-world")

    def test_markdown_toc(self):
        result = LOCAL_TOOLS["markdown_toc"](
            {"markdown": "# Title\n## Chapter One\n### Section A"})
        self.assertEqual(len(result["entries"]), 3)
        self.assertEqual(result["entries"][1]["title"], "Chapter One")
        self.assertEqual(result["entries"][1]["level"], 2)
        self.assertIn("[Chapter One](#chapter-one)", result["toc"])

    def test_json_pretty(self):
        result = LOCAL_TOOLS["json_pretty"]({"json": '{"a": 1, "b": [1, 2]}'})
        self.assertIn('"a": 1', result["pretty"])
        self.assertIn("\n", result["pretty"])

    def test_json_pretty_invalid(self):
        result = LOCAL_TOOLS["json_pretty"]({"json": "{not json"})
        self.assertIn("error", result)

    def test_csv_summary(self):
        result = LOCAL_TOOLS["csv_summary"]({"csv": "name,score\nSara,90\nNof,85"})
        self.assertEqual(result["rows"], 2)
        self.assertEqual(result["columns"], ["name", "score"])
        self.assertEqual(result["numeric"]["score"]["min"], 85.0)
        self.assertEqual(result["numeric"]["score"]["max"], 90.0)
        self.assertEqual(result["numeric"]["score"]["average"], 87.5)

    def test_json_flatten(self):
        result = LOCAL_TOOLS["json_flatten"](
            {"json": '{"user": {"name": "Sameera", "age": 20}}'})
        self.assertEqual(result["flat"], {"user.name": "Sameera", "user.age": 20})

    def test_flashcard_maker(self):
        result = LOCAL_TOOLS["flashcard_maker"](
            {"lines": "Array: a collection of items\nLoop: repeats code"})
        self.assertEqual(result["count"], 2)
        self.assertEqual(result["cards"][0]["front"], "What is Array?")
        self.assertEqual(result["cards"][0]["back"], "a collection of items")

    def test_study_plan(self):
        result = LOCAL_TOOLS["study_plan"](
            {"topics": ["Arrays", "Linked Lists", "Stacks", "Queues"], "days": 2})
        self.assertEqual(len(result["plan"]), 2)
        self.assertEqual(result["plan"][0]["topics"], ["Arrays", "Linked Lists"])
        self.assertEqual(result["plan"][1]["topics"], ["Stacks", "Queues"])

    def test_study_plan_invalid_days(self):
        self.assertIn("error", LOCAL_TOOLS["study_plan"]({"topics": ["A"], "days": 0}))

    def test_vocabulary_quiz(self):
        result = LOCAL_TOOLS["vocabulary_quiz"](
            {"lines": "Algorithm: خطوات لحل مشكلة"})
        self.assertEqual(result["count"], 1)
        self.assertIn("Algorithm", result["questions"][0]["question"])


class TestDemoTools(unittest.TestCase):
    def test_three_demo_tools(self):
        self.assertEqual(len(DEMO_TOOLS), 3)

    def test_demo_flag_and_note(self):
        for tool_id, func in DEMO_TOOLS.items():
            result = func({"query": "x", "username": "x"})
            self.assertTrue(result["demo"], tool_id)
            self.assertIn("no live api", result["note"].lower(), tool_id)


if __name__ == "__main__":
    unittest.main()
