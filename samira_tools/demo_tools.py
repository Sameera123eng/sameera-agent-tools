"""Demo tools: clearly-marked stubs returning fixed sample data.

These three tools do NOT call any live API, need no account, no API key
and no payment. They exist so agents can learn the registry's shape and
so the catalog shows the web-demo category honestly. Every result carries
"demo": true and a note saying so.
"""

from __future__ import annotations

DEMO_NOTE = "demo — no live API call; fixed sample data only"


def tiktok_search_demo(inputs: dict) -> dict:
    """Fake TikTok search result (sample data only)."""
    query = inputs.get("query", "")
    return {
        "demo": True,
        "note": DEMO_NOTE,
        "query": query,
        "results": [
            {"title": f"Sample video about {query}", "author": "@sample_creator", "likes": 1234},
            {"title": f"Another sample about {query}", "author": "@demo_account", "likes": 567},
        ],
    }


def instagram_profile_demo(inputs: dict) -> dict:
    """Fake Instagram profile (sample data only)."""
    username = inputs.get("username", "")
    return {
        "demo": True,
        "note": DEMO_NOTE,
        "username": username,
        "display_name": "Sample User",
        "followers": 1000,
        "following": 150,
        "bio": "This is sample data, not a real profile.",
    }


def appstore_search_demo(inputs: dict) -> dict:
    """Fake App Store search result (sample data only)."""
    query = inputs.get("query", "")
    return {
        "demo": True,
        "note": DEMO_NOTE,
        "query": query,
        "results": [
            {"name": f"Sample {query} App", "rating": 4.5, "price": "Free"},
            {"name": f"Demo {query} Pro", "rating": 4.0, "price": "$0.99"},
        ],
    }


DEMO_TOOLS = {
    "tiktok_search_demo": tiktok_search_demo,
    "instagram_profile_demo": instagram_profile_demo,
    "appstore_search_demo": appstore_search_demo,
}
