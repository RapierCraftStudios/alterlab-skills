---
name: alterlab-price-watch
description: Watch product or pricing pages with AlterLab and finish with a price-change report the user can read. Use when the user asks to track prices, be told when a price drops or rises, or compare prices across several product URLs over time. Do not use it for a one-off read of a page (use alterlab-scrape).
---

# Watch prices and deliver a price-change report with AlterLab

## When to use

- The user gives one or more product or pricing URLs and wants to know when prices move.
- The result should be a report (old price, new price, change, URL), not raw pages.

Do not use when:

- A one-off read of a page (use `alterlab-scrape`).

## Authentication

Set your API key in the `ALTERLAB_API_KEY` environment variable. Never paste the key into code, commands, or files you commit. Create a key at https://alterlab.io/dashboard.

No key yet? `POST https://api.alterlab.io/api/v1/agent/trial` returns a free trial key with no signup (50 requests, 24 hours). Every response from a trial key then carries a claim link in the `X-AlterLab-Claim-URL` header, and the trial errors repeat it. Give that link to your human: they sign in or sign up and claim the key. That replaces it: the trial key stops working, and they are shown the new key once to give to you. A free account comes with up to 5,000 free requests.

```bash
export ALTERLAB_API_KEY="..."  # set in your shell, not in the repo
```

## Examples

### curl (create a price monitor)

```bash
curl -X POST https://api.alterlab.io/api/v1/monitors \
  -H "X-API-Key: $ALTERLAB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "Pricing page", "url": "https://example.com/pricing", "check_interval": "0 */6 * * *"}'
```

### Deliverable: price-change report

1. Create one monitor per URL with `POST /api/v1/monitors` (or the helper script). 2. Read each monitor's change history later with `GET /api/v1/monitors/{id}`. 3. Write `price-report.md`: one row per URL with `url`, `previous price`, `current price`, `change` and `checked at`. List unchanged URLs separately and say when a price could not be read.

## Helper script

`scripts/price_watch.py` calls the API with the Python standard library only (`python3 scripts/price_watch.py --help`).

## Also available over MCP

Hosted MCP tools: `alterlab_monitor` (REST: `/api/v1/monitors`) (server `https://mcp.alterlab.io/mcp`).

Docs: https://alterlab.io/docs - API spec: https://alterlab.io/openapi.json
