---
name: alterlab-monitor
description: Watch a web page for changes with AlterLab monitors and scheduled scrapes. Use when the user asks to be told when a price, page or listing changes, or to re-scrape a URL on a schedule.
---

# Monitor a page for changes with AlterLab

## When to use

- The user wants ongoing change detection rather than a one-off fetch.
- A scrape should repeat on a cron schedule.
- The user wants an alert rule (low credits, failure rates) or an account webhook.

Do not use when:

- A one-off read (use `alterlab-scrape`).

## Authentication

Set your API key in the `ALTERLAB_API_KEY` environment variable. Never paste the key into code, commands, or files you commit. Create a key at https://alterlab.io/dashboard.

No key yet? `POST https://api.alterlab.io/api/v1/agent/trial` returns a free trial key with no signup (50 requests, 24 hours). Every response from a trial key then carries a claim link in the `X-AlterLab-Claim-URL` header, and the trial errors repeat it. Give that link to your human: they sign in or sign up and claim the key. That replaces it: the trial key stops working, and they are shown the new key once to give to you. A free account comes with up to 5,000 free requests.

```bash
export ALTERLAB_API_KEY="..."  # set in your shell, not in the repo
```

## Examples

### curl (monitor)

```bash
curl -X POST https://api.alterlab.io/api/v1/monitors \
  -H "X-API-Key: $ALTERLAB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "Pricing page", "url": "https://example.com/pricing", "check_interval": "0 */6 * * *"}'
```

### curl (scheduled scrape)

```bash
curl -X POST https://api.alterlab.io/api/v1/schedules \
  -H "X-API-Key: $ALTERLAB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "Daily scrape", "urls": ["https://example.com/pricing"], "cron": "0 6 * * *"}'
```

## Helper script

`scripts/monitor.py` calls the API with the Python standard library only (`python3 scripts/monitor.py --help`).

## Also available over MCP

Hosted MCP tools: `alterlab_monitor`, `alterlab_schedule`, `alterlab_alert_rule`, `alterlab_webhook` (REST: `/api/v1/monitors`, `/api/v1/schedules`, `/api/v1/alerts/rules`, `/api/v1/user-webhooks`) (server `https://mcp.alterlab.io/mcp`).

Docs: https://alterlab.io/docs - API spec: https://alterlab.io/openapi.json
