# AlterLab for Claude

AlterLab gives Claude live web pages as clean data. Ask for a page, a search, a whole site or named fields, and Claude picks the right AlterLab skill and returns Markdown, text, HTML or JSON. Pages that build their content with JavaScript load in a real browser.

## What is included

| Skill | Use it to |
|---|---|
| `alterlab-scrape` | Read one web page |
| `alterlab-search` | Search the web |
| `alterlab-crawl` | Read or list every page of a site |
| `alterlab-extract` | Get named fields as JSON |
| `alterlab-monitor` | Watch a page for changes |
| `alterlab-serp` | Get search rankings |
| `alterlab-research` | Get a report with sources |
| `alterlab-knowledge` | Look up the AlterLab docs, free |
| `alterlab-store` | Run a ready-made data product |
| `alterlab-hands` | Work in your own signed-in accounts, with your approval |

The plugin also connects the hosted AlterLab MCP server at `https://mcp.alterlab.io/mcp`.

## Set up

1. Install the plugin.
2. When Claude asks, sign in to AlterLab in your browser. New accounts get up to 5,000 free requests, with no card.
3. The helper scripts in the skills call the AlterLab API directly. To use them, create a key in the [dashboard](https://alterlab.io/dashboard) and set it as `ALTERLAB_API_KEY`. The key is sent only to `api.alterlab.io`.

To install from this repository in Claude Code:

```
/plugin marketplace add RapierCraftStudios/alterlab-skills
/plugin install alterlab-skills@alterlab
```

## Try it

- Read https://books.toscrape.com/ and list the first five books with their prices.
- Search for the status of PEP 750 and answer with links.
- List every page on https://quotes.toscrape.com/ before reading any.

## Cost and data

You pay per successful request. Prices are on the [pricing page](https://alterlab.io/pricing). AlterLab receives the addresses, searches and options that Claude sends to it. See the [privacy policy](https://alterlab.io/privacy).

Only collect data you are allowed to access, and follow each site's terms.

## Help

[Documentation](https://alterlab.io/docs/integrations/mcp) · support@alterlab.io

The files in `agent-skills/` are copied from the AlterLab release. Please do not edit them by hand.
