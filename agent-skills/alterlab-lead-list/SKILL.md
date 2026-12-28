---
name: alterlab-lead-list
description: Turn a public directory or listing site into a lead list CSV with AlterLab. Use when the user asks for a list of businesses, companies or contacts from a directory, member list or search-results site. Do not use it for pages behind the user's login (use alterlab-hands).
---

# Build a lead list from a directory site with AlterLab

## When to use

- The user wants rows (name, website, location, public contact) from a public site.
- The result should be a CSV the user can import, not page text.

Do not use when:

- The data is behind a login (use `alterlab-hands`).

## Authentication

Set your API key in the `ALTERLAB_API_KEY` environment variable. Never paste the key into code, commands, or files you commit. Create a key at https://alterlab.io/dashboard.

No key yet? `POST https://api.alterlab.io/api/v1/agent/trial` returns a free trial key with no signup (50 requests, 24 hours). Every response from a trial key then carries a claim link in the `X-AlterLab-Claim-URL` header, and the trial errors repeat it. Give that link to your human: they sign in or sign up and claim the key. That replaces it: the trial key stops working, and they are shown the new key once to give to you. A free account comes with up to 5,000 free requests.

```bash
export ALTERLAB_API_KEY="..."  # set in your shell, not in the repo
```

## Examples

### curl (crawl a directory)

```bash
curl -X POST https://api.alterlab.io/api/v1/crawl \
  -H "X-API-Key: $ALTERLAB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://docs.example.com", "max_pages": 50}'
```

### Deliverable: lead list CSV

1. Crawl the directory with `POST /api/v1/crawl` (or the helper script) and poll `GET /api/v1/crawl/{id}`. 2. Pull `name`, `website`, `location` and any public contact from each page with `alterlab-extract`. 3. Drop duplicates by website and write `leads.csv`. Use only contact details the page publishes.

## Helper script

`scripts/lead_list.py` calls the API with the Python standard library only (`python3 scripts/lead_list.py --help`).

## Also available over MCP

Hosted MCP tools: `alterlab_crawl`, `alterlab_extract` (server `https://mcp.alterlab.io/mcp`).

Docs: https://alterlab.io/docs - API spec: https://alterlab.io/openapi.json
