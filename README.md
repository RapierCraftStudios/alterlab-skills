# AlterLab Agent Skills

Give your AI agent live web data and reusable workflows. Read a page, search the web, extract named fields or monitor changes. Ask for a finished report, not just raw pages.

## Install in Claude Code, Codex, Cursor and other supported agents

```bash
npx skills add RapierCraftStudios/alterlab-skills
```

For one workflow, install just that skill:

```bash
npx skills add RapierCraftStudios/alterlab-skills --skill alterlab-price-watch
```

Choose your agent and installation scope when prompted. See the [skills CLI documentation](https://skills.sh/docs/cli).

## Start with a useful outcome

| Skill | Ask your agent to | Output |
|---|---|---|
| [`alterlab-price-watch`](agent-skills/alterlab-price-watch/SKILL.md) | Monitor product pages and report price changes | Markdown report |
| [`alterlab-rank-report`](agent-skills/alterlab-rank-report/SKILL.md) | Check keyword positions for your domain | CSV with positions and engine used |
| [`alterlab-lead-list`](agent-skills/alterlab-lead-list/SKILL.md) | Collect publicly available company information from an authorized directory | Deduplicated CSV |

## All skills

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
| `alterlab-hands` | Work in your own signed-in accounts, with your approval; see current availability in the docs |
| `alterlab-price-watch` | Deliver a price-change report |
| `alterlab-rank-report` | Deliver a keyword rank CSV |
| `alterlab-lead-list` | Deliver a public company directory CSV |

The plugin also connects the hosted AlterLab MCP server at `https://mcp.alterlab.io/mcp`.

## Set up

1. Install the skills using the CLI above, or use the Claude Code plugin below.
2. For direct API use, create a key in the [dashboard](https://alterlab.io/dashboard?utm_source=github&utm_medium=readme&utm_campaign=alterlab-skills) and set `ALTERLAB_API_KEY` in your shell; do not place it in source files. See the individual skill for the keyless trial and claim flow. New accounts get up to 5,000 free requests, with no card.
3. The helper scripts in the skills call the AlterLab API directly. The key is sent only to `api.alterlab.io`.

The Claude Code plugin additionally connects the hosted AlterLab MCP server; when prompted, sign in in your browser.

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

You pay per successful request. Prices are on the [pricing page](https://alterlab.io/pricing). AlterLab receives the addresses, searches and options that your agent sends to it. See the [privacy policy](https://alterlab.io/privacy).

Only collect data you are allowed to access, and follow each site's terms. Get approval before creating ongoing monitors or running large or separately billed jobs. Use lead lists only for lawful, consent-based outreach.

## Help

[Documentation](https://alterlab.io/docs/integrations/mcp) · support@alterlab.io

The files in `agent-skills/` are copied from the AlterLab release. Please do not edit them by hand.
