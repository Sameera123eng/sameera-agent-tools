"""Command-line interface for sameera-agent-tools.

Usage:
    python -m samira_tools.cli list [--category text] [--kind local]
    python -m samira_tools.cli search <query>
    python -m samira_tools.cli info <tool-id>
    python -m samira_tools.cli run <tool-id> --input '{"text": "hello"}'

Local tools really run on your machine. Demo tools return fixed sample
data and say so in their output — no live API calls, no keys, no payments.
"""

from __future__ import annotations

import argparse
import json
import sys

from .demo_tools import DEMO_TOOLS
from .local_tools import LOCAL_TOOLS
from .registry import ToolNotFoundError, load_registry


def _print_json(data) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False))


def cmd_list(args) -> int:
    registry = load_registry()
    tools = registry.list(category=args.category, kind=args.kind)
    for tool in tools:
        print(f"{tool['id']:26} [{tool['kind']:5}] {tool['category']:9} {tool['name']}")
    print(f"\n{len(tools)} tool(s)")
    return 0


def cmd_search(args) -> int:
    registry = load_registry()
    tools = registry.search(args.query)
    for tool in tools:
        print(f"{tool['id']:26} [{tool['kind']:5}] {tool['name']} — {tool['description']}")
    print(f"\n{len(tools)} match(es)")
    return 0


def cmd_info(args) -> int:
    registry = load_registry()
    try:
        tool = registry.get(args.tool_id)
    except ToolNotFoundError as exc:
        print(exc, file=sys.stderr)
        return 1
    _print_json(tool)
    return 0


def cmd_run(args) -> int:
    registry = load_registry()
    try:
        tool = registry.get(args.tool_id)
    except ToolNotFoundError as exc:
        print(exc, file=sys.stderr)
        return 1
    try:
        inputs = json.loads(args.input) if args.input else dict(tool.get("example", {}))
    except json.JSONDecodeError as exc:
        print(f"invalid --input JSON: {exc}", file=sys.stderr)
        return 1
    if not isinstance(inputs, dict):
        print("--input must be a JSON object", file=sys.stderr)
        return 1
    if tool["kind"] == "local":
        result = LOCAL_TOOLS[args.tool_id](inputs)
    else:
        result = DEMO_TOOLS[args.tool_id](inputs)
    _print_json(result)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="samira-tools",
        description="Sameera Agent Tools — a small, local-first catalog of tools for AI agents.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List tools, optionally filtered.")
    p_list.add_argument("--category", choices=["text", "data", "study", "web-demo"])
    p_list.add_argument("--kind", choices=["local", "demo"])
    p_list.set_defaults(func=cmd_list)

    p_search = sub.add_parser("search", help="Search tools by keyword.")
    p_search.add_argument("query")
    p_search.set_defaults(func=cmd_search)

    p_info = sub.add_parser("info", help="Show one tool's full registry entry.")
    p_info.add_argument("tool_id")
    p_info.set_defaults(func=cmd_info)

    p_run = sub.add_parser("run", help="Run a tool (local tools run for real; demo tools return sample data).")
    p_run.add_argument("tool_id")
    p_run.add_argument("--input", default=None, help="JSON object of inputs; defaults to the tool's example.")
    p_run.set_defaults(func=cmd_run)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
