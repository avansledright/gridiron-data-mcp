# GridIron Data MCP server: NFL fantasy football data in Claude and ChatGPT

[![mcptry](https://mcptry.com/badge/io.github.avansledright/gridiron-data)](https://mcptry.com/servers/io.github.avansledright/gridiron-data)

**An MCP server for NFL fantasy football data.** Ask Claude, ChatGPT, Claude Code, Cursor, Gemini CLI or any MCP client about players, weekly and rest-of-season projections, stats, snap shares, matchups, coverage splits, news, injury changes and player-prop probabilities, and it answers from live [GridIron Data](https://www.gridirondata.com) numbers instead of guessing.

This is the official, hosted GridIron Data MCP server. There's nothing to install or run: point your assistant at

```
https://api.gridirondata.com/mcp
```

- **Transport:** Streamable HTTP.
- **Auth:** sign in with a GridIron Data account over OAuth, or send an API key as `Authorization: Bearer <key>`.
- **Free plan:** [get a free key](https://www.gridirondata.com/pages/signup.html) (no credit card). It covers player lookups, this week's projections and last week's box scores, 250 requests a month. Every plan's key works with the MCP server; the plan decides which tools answer.

<!-- mcp-name: io.github.avansledright/gridiron-data -->

## Setup

Full guide with screenshots, example questions and troubleshooting: https://www.gridirondata.com/pages/guide-mcp.html

### Claude (claude.ai, Desktop, mobile)

Customize > Connectors > + Add > **Add custom connector**, paste `https://api.gridirondata.com/mcp`, then sign in with your GridIron Data account. Free Claude plans get one custom connector; on Team and Enterprise, an owner adds it under Organization settings. [Claude guide](https://www.gridirondata.com/pages/guide-mcp-claude.html)

### Claude Code

```bash
claude mcp add --transport http --scope user gridiron-data https://api.gridirondata.com/mcp
```

Then run `/mcp` to authenticate. To use an API key instead, add `--header "Authorization: Bearer YOUR_KEY"`. [Claude Code guide](https://www.gridirondata.com/pages/guide-mcp-claude-code.html)

### ChatGPT

On the web: Plugins > + > **Add custom MCP server**, URL `https://api.gridirondata.com/mcp`, sign in, then pick it with `@` in a chat. [ChatGPT guide](https://www.gridirondata.com/pages/guide-mcp-chatgpt.html)

### Cursor

In `~/.cursor/mcp.json`:

```json
{ "mcpServers": { "gridiron-data": { "url": "https://api.gridirondata.com/mcp" } } }
```

Sign in when prompted, or add `"headers": { "Authorization": "Bearer ${env:GRIDIRON_API_KEY}" }`. The same JSON works in other `mcpServers` clients. [Cursor guide](https://www.gridirondata.com/pages/guide-mcp-cursor.html)

### Gemini CLI

```bash
gemini extensions install https://github.com/avansledright/gridiron-data-mcp
```

Then `/mcp auth gridiron-data`. [Gemini guide](https://www.gridirondata.com/pages/guide-mcp-gemini.html)

### Other clients

GitHub Copilot in VS Code, OpenAI Codex, Windsurf and Microsoft Copilot Studio each have a setup page linked from the [MCP guide](https://www.gridirondata.com/pages/guide-mcp.html).

## Example: a fantasy football agent in 50 lines of Python

[`examples/agent.py`](examples/agent.py) is a small agent built on the Anthropic Python SDK's tool runner and the GridIron Data REST API. It works on the free plan: it looks players up and compares this week's projections.

```bash
pip install anthropic
export ANTHROPIC_API_KEY=...   # your Anthropic API key
export GRIDIRON_API_KEY=...    # free key: https://www.gridirondata.com/pages/signup.html
python examples/agent.py "Is Josh Allen a top-5 QB in PPR this week?"
```

Each question uses a few of the free plan's 250 monthly requests. The free key also returns last week's box scores (`/stats/{player_id}/{season}`) if you want to add a tool for them. For more (every week of stats, snaps, news, rest-of-season projections), upgrade the same key to Basic and add functions for those endpoints from the [API docs](https://www.gridirondata.com/pages/docs.html).

## Tools

| Tool | What it does | Lowest plan |
|---|---|---|
| `list_players` | List players, optionally by position, paginated | Free |
| `search_players` | Find players by name (optional position) | Free |
| `get_player` | Player profile: team, position, injury status | Free |
| `get_player_career` | Career profile for dynasty: draft slot, college, age, fantasy points by season (2020 on) | Basic |
| `get_player_by_espn_id` | Look up a player by ESPN id | Free |
| `get_player_by_gsis_id` | Look up a player by NFL GSIS id | Free |
| `get_projections` | Weekly projections, PPR / half / standard | Free (current week) |
| `get_ros_projections` | Rest-of-season projections | Basic |
| `get_schedule` | Regular-season schedule with scores | Basic |
| `get_byes` | Bye weeks by team | Basic |
| `get_player_stats` | Weekly and season stats, 2020 to the current season | Free (last week's box scores); Basic for the rest |
| `get_deviations` | Boom/bust: actual vs projected | Basic |
| `get_snap_share` | Weekly snap share and role trend | Basic |
| `get_matchups` | A player's history against an opponent | Basic |
| `get_player_news` | Impact-tagged news for a player | Basic |
| `request_news_scrape` | Ask for a fresh news pull for a player | Basic |
| `get_latest_news` | League-wide latest news feed | Basic |
| `get_coverage_splits` | A receiver vs man and zone and each coverage shell (2025), plus vs blitz (2026 to date) | Basic |
| `get_defense_coverage` | A defense's man/zone rate, shell mix, blitz and pressure rate | Basic |
| `get_coverage_matchup` | A receiver's splits next to this week's opponent's coverage, with a one-line read | Basic |
| `get_injury_changes` | Feed of injury-status changes | Pro |
| `get_prop_probability` | P(over/under) and fair no-vig odds for a player stat line | Pro |
| `get_defense_vs_position` | What each defense allows to QB / RB / WR / TE | Pro |
| `get_depth_chart` | Depth charts and starters | Pro |
| `get_inactives` | Official game-day inactives | Pro |

Plans and prices: https://www.gridirondata.com/pages/pricing.html

Player IDs are `"First Last#POS"` (for example `"Josh Allen#QB"`), matched case-insensitively. Scoring is `ppr` (default), `half` or `standard`. Prop numbers are a model estimate, not betting advice.

## Links

- MCP setup guide: https://www.gridirondata.com/pages/guide-mcp.html
- Free API key: https://www.gridirondata.com/pages/signup.html
- Website: https://www.gridirondata.com
- REST API docs: https://www.gridirondata.com/pages/docs.html · OpenAPI spec: https://www.gridirondata.com/openapi.json
- Privacy: https://www.gridirondata.com/pages/privacy.html · Terms: https://www.gridirondata.com/pages/terms.html
- MCP Registry: `io.github.avansledright/gridiron-data`

## License

The files in this repository are MIT licensed. Use of the GridIron Data service is governed by its [terms](https://www.gridirondata.com/pages/terms.html).
