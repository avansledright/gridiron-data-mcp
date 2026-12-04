"""A fantasy football agent in about 50 lines of code: Claude + the GridIron Data API (free plan).

    pip install anthropic
    export ANTHROPIC_API_KEY=...   # https://platform.claude.com
    export GRIDIRON_API_KEY=...    # free key: https://www.gridirondata.com/pages/signup.html
    python agent.py "Is Josh Allen a top-5 QB in PPR this week?"

Uses player lookups and the current week's projections, both on the free plan
(which also includes last week's box scores). The free plan is 250 requests a month;
each question uses a handful.
"""
import json, os, sys
import urllib.error, urllib.parse, urllib.request

import anthropic
from anthropic import beta_tool

BASE = "https://api.gridirondata.com/api/v1"
KEY = os.environ["GRIDIRON_API_KEY"]


def call(path: str, **params) -> str:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    req = urllib.request.Request(f"{BASE}{path}?{query}", headers={"x-api-key": KEY})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read().decode()
    except urllib.error.HTTPError as e:  # errors are JSON too (e.g. the week the free plan covers)
        return e.read().decode()


@beta_tool
def search_players(name: str, position: str | None = None) -> str:
    """Find NFL players by full or partial name. Returns ids like "Josh Allen#QB", team, injury status.

    Args:
        name: Full or partial player name.
        position: Optional position filter: QB, RB, WR, TE, K or DST.
    """
    return call("/players/search", name=name, position=position, limit=5)


@beta_tool
def get_projections(week: int, position: str | None = None, team: str | None = None,
                    scoring: str = "ppr") -> str:
    """Projected fantasy points for one NFL week, highest first. The free plan covers the current week only.

    Args:
        week: NFL week, 1-18.
        position: Optional position filter: QB, RB, WR, TE, K or DST.
        team: Optional team code, e.g. ATL.
        scoring: ppr, half or standard.
    """
    text = call(f"/projections/{week}", position=position, team=team, scoring=scoring)
    data = json.loads(text) if text.startswith("{") else {}
    if "projections" not in data:
        return text
    data["projections"] = data["projections"][:40]  # keep the context small: top 40 rows
    return json.dumps(data)


client = anthropic.Anthropic()
runner = client.beta.messages.tool_runner(
    model="claude-sonnet-5-5",
    max_tokens=16000,
    betas=["server-side-fallback-2026-07-01"],
    fallbacks="default",  # if a request is declined, the API retries it on a fallback model
    system="You are a fantasy football assistant. Use the tools for every number; never guess. "
           "Look players up first, then compare projections and note injuries. If you don't know "
           "the current NFL week, ask for one: a plan error names the week the free plan covers.",
    tools=[search_players, get_projections],
    messages=[{"role": "user", "content": " ".join(sys.argv[1:]) or "Who are the top 5 PPR running backs this week?"}],
)
print("".join(b.text for b in runner.until_done().content if b.type == "text"))
