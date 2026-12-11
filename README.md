# Sameera Agent Tools

A small, honest, local-first catalog of **12 tools for AI agents** — written from scratch by Sameera Khaled Ahmed Al-Tashi. Purple, bilingual (Arabic + English), and dependency-free.

> Inspired by the *idea* of an agent-tools catalog (a searchable list of tools an agent can call). **Not a copy or fork of any other project**: all code, tool definitions, text and design here are original. No other project's code, branding or copy was used.

## What it is

- A **registry** (`tools.json`) describing 12 tools: id, names, category, description, input schema and an example.
- A **Python package** (`samira_tools/`, standard library only) that loads the registry and runs the tools from the command line.
- A **web catalog** (`web/index.html`, single file) that lists the tools with search and category filters.

## Honest scope — please read

- **9 local tools really run** on your machine: text, data and study tools. No network, no keys, no payments.
- **3 web-demo tools are clearly-marked demo stubs** (`tiktok_search_demo`, `instagram_profile_demo`, `appstore_search_demo`). They return **fixed sample data** and never call a live API. They exist so the catalog shows the web-demo category and so agents can learn the registry shape — not to pretend to search TikTok, Instagram or the App Store.
- This is a **small learning catalog**, not a 3,700-tool platform. It does not proxy APIs, manage keys, or charge anyone.

## Tool list

| # | Tool | Category | Kind |
|---|------|----------|------|
| 1 | word_count — Word Counter | text | local |
| 2 | slugify — Slugify | text | local |
| 3 | markdown_toc — Markdown TOC | text | local |
| 4 | json_pretty — JSON Pretty Printer | data | local |
| 5 | csv_summary — CSV Summary | data | local |
| 6 | json_flatten — JSON Flattener | data | local |
| 7 | flashcard_maker — Flashcard Maker | study | local |
| 8 | study_plan — Study Planner | study | local |
| 9 | vocabulary_quiz — Vocabulary Quiz | study | local |
| 10 | tiktok_search_demo — TikTok Search (Demo) | web-demo | **demo** |
| 11 | instagram_profile_demo — Instagram Profile (Demo) | web-demo | **demo** |
| 12 | appstore_search_demo — App Store Search (Demo) | web-demo | **demo** |

## Quickstart

Requires Python **3.11+**. No dependencies to install.

```bash
# List all tools
python -m samira_tools list

# Only local tools, or only one category
python -m samira_tools list --kind local
python -m samira_tools list --category study

# Search
python -m samira_tools search json

# Show one tool's full registry entry
python -m samira_tools info word_count

# Run a local tool (uses the tool's example when --input is omitted)
python -m samira_tools run word_count
python -m samira_tools run word_count --input '{"text": "Hello world"}'
python -m samira_tools run json_pretty --input '{"json": "{\"a\": 1}"}'

# Run a demo tool (returns fixed sample data, flagged "demo": true)
python -m samira_tools run tiktok_search_demo --input '{"query": "python"}'
```

Or install it as a command:

```bash
pip install .
samira-tools list
```

### Web catalog

```bash
python -m http.server 8000
# open http://localhost:8000/web/
```

The page fetches `tools.json`, so it needs a local server (opening the file directly will not load the tools). Use the search box, the category buttons, and the العربية / English toggle.

## Tests

```bash
python -m unittest discover -s tests -v
```

## How to add a tool

1. Add an entry to `tools.json` (id, name, name_ar, category, description, description_ar, kind, inputs schema, example). Categories: `text`, `data`, `study`, `web-demo`. Kind: `local` (real implementation) or `demo` (fixed sample data only).
2. If `local`, implement it in `samira_tools/local_tools.py` and register it in `LOCAL_TOOLS`. If `demo`, add a stub in `samira_tools/demo_tools.py` that returns sample data with `"demo": true`.
3. Add tests in `tests/`.
4. Never add a tool that calls a live API without saying so in its description and marking it clearly — and never commit API keys.

## Project layout

```
sameera-agent-tools/
├── tools.json                  # the registry (12 tools)
├── samira_tools/
│   ├── __init__.py
│   ├── __main__.py             # python -m samira_tools
│   ├── registry.py             # load/list/search/get
│   ├── local_tools.py          # the 9 real tools
│   ├── demo_tools.py           # the 3 demo stubs
│   └── cli.py                  # list/search/info/run
├── tests/                      # unittest suites
├── web/index.html              # bilingual catalog page
├── README.md
├── CONTRIBUTING.md
└── LICENSE                     # MIT
```

## License

MIT — see [LICENSE](LICENSE). Copyright © 2026 Sameera Khaled Ahmed Al-Tashi.

---

## بالعربية

«أدوات سميرة للوكلاء» — كتالوج صغير وصادق من 12 أداة لوكلاء الذكاء الاصطناعي، مكتوب من الصفر.

- **9 أدوات تعمل فعلاً** على جهازك (نص، بيانات، دراسة) بدون إنترنت ولا مفاتيح ولا دفع.
- **3 أدوات تجريبية** فقط (بحث تيك توك، ملف إنستغرام، بحث متجر التطبيقات) تعيد بيانات عيّنة ثابتة، ولا تتصل بأي خدمة حقيقية.
- هذا كتالوج تعليمي صغير، وليس منصة فيها آلاف الأدوات، ولا ينسخ كود أي مشروع آخر.
