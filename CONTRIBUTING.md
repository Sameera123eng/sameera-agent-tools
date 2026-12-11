# Contributing to Sameera Agent Tools

Thank you for helping! This is a small, original project — please keep it that way.

## Rules

1. **Original work only.** Do not copy code, text, branding or designs from other projects. If an idea is inspired by another tool, say so in your pull request and write your own implementation.
2. **Honesty first.** A tool that calls a live API must say so in its description and must never pretend demo data is real. Demo tools return fixed sample data and carry `"demo": true`.
3. **No secrets.** Never commit API keys, passwords, tokens or personal data.
4. **Keep it small.** Prefer simple, dependency-free Python (standard library only).

## How to add a tool

1. Add an entry to `tools.json` (see README for the fields and categories).
2. Implement it in `samira_tools/local_tools.py` (local) or stub it in `samira_tools/demo_tools.py` (demo).
3. Add tests in `tests/` and run `python -m unittest discover -s tests -v` — all tests must pass.
4. Update the tool table in `README.md`.

## Style

- Python 3.11+, standard library only.
- Arabic + English where users see text (tool names and descriptions).
- Keep functions small and pure where possible.
