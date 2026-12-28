---
name: alterlab-rank-report
description: Check where a site ranks for a list of keywords with AlterLab and finish with a rank report as a CSV. Use when the user asks for a search rank report, keyword positions for their domain, or where competitors rank. Do not use it to read the result pages (use alterlab-search).
---

# Check keyword rankings and deliver a rank report with AlterLab

## When to use

- The user gives a domain and a list of keywords and wants their positions.
- The result should be a table (keyword, position, URL), not raw search results.

Do not use when:

- You want each result page read (use `alterlab-search`).

## Authentication

Set your API key in the `ALTERLAB_API_KEY` environment variable. Never paste the key into code, commands, or files you commit. Create a key at https://alterlab.io/dashboard.

No key yet? `POST https://api.alterlab.io/api/v1/agent/trial` returns a free trial key with no signup (50 requests, 24 hours). Every response from a trial key then carries a claim link in the `X-AlterLab-Claim-URL` header, and the trial errors repeat it. Give that link to your human: they sign in or sign up and claim the key. That replaces it: the trial key stops working, and they are shown the new key once to give to you. A free account comes with up to 5,000 free requests.

```bash
export ALTERLAB_API_KEY="..."  # set in your shell, not in the repo
```

## Examples

### curl (one keyword)

```bash
curl -X POST https://api.alterlab.io/api/v1/serp \
  -H "X-API-Key: $ALTERLAB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "best web scraping api", "search_engine": "google", "num_results": 10}'
```

### Deliverable: rank report CSV

1. Run one `POST /api/v1/serp` per keyword (or the helper script). 2. For each response find the first organic result whose URL is on the user's domain; its position is the rank, empty when it is not in the results. 3. Write `rank-report.csv` with columns `keyword`, `position`, `url`, `engine_used`. Keep `engine_used` because a Google request is served by Bing.

## Helper script

`scripts/rank_report.py` calls the API with the Python standard library only (`python3 scripts/rank_report.py --help`).

## Also available over MCP

Hosted MCP tools: `alterlab_serp` (REST: `POST /api/v1/serp`) (server `https://mcp.alterlab.io/mcp`).

Docs: https://alterlab.io/docs - API spec: https://alterlab.io/openapi.json
