"""Implementations of the 9 local tools.

All pure Python, standard library only. Each function takes a dict of
inputs (as described in tools.json) and returns a JSON-serializable dict.

Demo tools (tiktok_search_demo, instagram_profile_demo, appstore_search_demo)
are NOT implemented here — they live in demo_tools.py and return fixed
sample data with an explicit "demo" flag. No live API calls anywhere.
"""

from __future__ import annotations

import csv
import io
import json
import re
import unicodedata


def word_count(inputs: dict) -> dict:
    """Count words, characters, lines and sentences in a text."""
    text = inputs.get("text", "")
    words = text.split()
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    return {
        "words": len(words),
        "characters": len(text),
        "characters_no_spaces": len(text.replace(" ", "")),
        "lines": text.count("\n") + 1 if text else 0,
        "sentences": len(sentences),
    }


def slugify(inputs: dict) -> dict:
    """Turn a title into a URL-friendly slug."""
    text = inputs.get("text", "")
    # Strip accents (e.g. café -> cafe), keep ASCII letters/digits/hyphens.
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
    return {"slug": slug}


def markdown_toc(inputs: dict) -> dict:
    """Build a table of contents from Markdown headings."""
    markdown = inputs.get("markdown", "")
    entries = []
    for line in markdown.splitlines():
        match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if match:
            level = len(match.group(1))
            title = match.group(2).strip()
            anchor = re.sub(r"[^a-z0-9\- ]", "", title.lower()).replace(" ", "-")
            entries.append({"level": level, "title": title, "anchor": anchor})
    toc_lines = [
        "  " * (e["level"] - 1) + f"- [{e['title']}](#{e['anchor']})" for e in entries
    ]
    return {"entries": entries, "toc": "\n".join(toc_lines)}


def json_pretty(inputs: dict) -> dict:
    """Parse a JSON string and return it pretty-printed."""
    raw = inputs.get("json", "")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        return {"error": f"invalid JSON: {exc}"}
    return {"pretty": json.dumps(data, indent=2, ensure_ascii=False)}


def csv_summary(inputs: dict) -> dict:
    """Summarize CSV text: rows, columns, numeric min/max/average."""
    raw = inputs.get("csv", "")
    reader = csv.DictReader(io.StringIO(raw))
    if reader.fieldnames is None:
        return {"error": "empty CSV: no header row"}
    rows = list(reader)
    columns = reader.fieldnames
    numeric: dict[str, dict] = {}
    for col in columns:
        values = []
        for row in rows:
            try:
                values.append(float(row[col]))
            except (TypeError, ValueError):
                pass
        if values:
            numeric[col] = {
                "count": len(values),
                "min": min(values),
                "max": max(values),
                "average": round(sum(values) / len(values), 4),
            }
    return {"rows": len(rows), "columns": columns, "numeric": numeric}


def json_flatten(inputs: dict) -> dict:
    """Flatten nested JSON into dot-separated keys."""
    raw = inputs.get("json", "")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        return {"error": f"invalid JSON: {exc}"}

    flat: dict[str, object] = {}

    def _walk(value, prefix: str) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                _walk(item, f"{prefix}.{key}" if prefix else str(key))
        elif isinstance(value, list):
            for i, item in enumerate(value):
                _walk(item, f"{prefix}[{i}]")
        else:
            flat[prefix] = value

    _walk(data, "")
    return {"flat": flat}


def _parse_pairs(lines: str) -> list[dict]:
    """Parse 'left: right' lines, skipping blank lines and lines without ':'."""
    pairs = []
    for line in lines.splitlines():
        line = line.strip()
        if not line or ":" not in line:
            continue
        left, right = line.split(":", 1)
        pairs.append((left.strip(), right.strip()))
    return pairs


def flashcard_maker(inputs: dict) -> dict:
    """Turn 'term: definition' lines into question/answer flashcards."""
    pairs = _parse_pairs(inputs.get("lines", ""))
    cards = [
        {"front": f"What is {term}?", "back": definition} for term, definition in pairs
    ]
    return {"cards": cards, "count": len(cards)}


def study_plan(inputs: dict) -> dict:
    """Split topics evenly across a number of study days."""
    topics = list(inputs.get("topics", []))
    days = inputs.get("days", 1)
    if not isinstance(days, int) or days < 1:
        return {"error": "days must be a positive integer"}
    if not topics:
        return {"error": "topics must not be empty"}
    plan: list[dict] = []
    per_day, extra = divmod(len(topics), days)
    index = 0
    for day in range(1, days + 1):
        take = per_day + (1 if day <= extra else 0)
        plan.append({"day": day, "topics": topics[index : index + take]})
        index += take
    return {"plan": plan, "days": days, "topics_per_day": per_day + (1 if extra else 0)}


def vocabulary_quiz(inputs: dict) -> dict:
    """Turn 'word: meaning' lines into quiz questions."""
    pairs = _parse_pairs(inputs.get("lines", ""))
    questions = [
        {"question": f"What does '{word}' mean?", "answer": meaning}
        for word, meaning in pairs
    ]
    return {"questions": questions, "count": len(questions)}


# Map of tool id -> implementation, for the 9 local tools only.
LOCAL_TOOLS = {
    "word_count": word_count,
    "slugify": slugify,
    "markdown_toc": markdown_toc,
    "json_pretty": json_pretty,
    "csv_summary": csv_summary,
    "json_flatten": json_flatten,
    "flashcard_maker": flashcard_maker,
    "study_plan": study_plan,
    "vocabulary_quiz": vocabulary_quiz,
}
