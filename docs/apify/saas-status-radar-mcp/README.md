# SaaS Status Page & Outage Intelligence MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.003%20%2F%20status--check-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Monitor SaaS operational health, degraded components, and active incidents across **40+ curated providers** or custom public status pages over **Apify Standby MCP** (`/mcp`) or batch mode.

- **Actor Slug:** `saas-status-radar-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/saas-status-radar-mcp](https://apify.com/geetesh-gupta/saas-status-radar-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--saas-status-radar-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/saas-status-radar-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.003` per `status-check` (`$3.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `status-check` | **$0.003** / provider (`$3.00 / 1,000`) | Once per successfully resolved provider status report |

SSRF rejections, invalid inputs, and upstream failures incur **$0**.

## Features & MCP Tools (`/mcp`)

- **40+ Curated Provider Catalog:** Resolve slugs such as `github`, `stripe`, `openai`, `anthropic`, `cloudflare`, `atlassian`, `vercel`, `datadog`, `aws`, `gcp`, `azure`, `slack`, `notion`, `linear`, `figma`, `supabase`, `netlify`, `render`, `fly`, `twilio`, `sendgrid`, `sentry`, `pagerduty`, `npm`, `pypi`, `shopify`, `okta`, `auth0`, `snowflake`, `mongodb`, `fastly`, and `gitlab`.
- **Multi-Format Adapters:** Deterministic parsing for **Atlassian Statuspage v2** JSON (`/api/v2/summary.json`, `/api/v2/incidents.json`), **Instatus** JSON (`/summary.json`), and **RSS/Atom** feeds.
- **Normalized Severity Model:** `NONE`, `MINOR`, `MAJOR`, `CRITICAL`, `MAINTENANCE`, and `UNKNOWN`.
- **`check_saas_status`**: Check a single SaaS provider slug or custom public status page URL (`{ "providerOrUrl": "github" }`).
- **`check_stack_health`**: Check multiple providers in parallel with partial-failure isolation (`{ "providers": ["github", "cloudflare", "linear"] }`).

## Security, SSRF Protection & Privacy

Every custom URL and redirect hop is validated against private/reserved IPv4 & IPv6 ranges and internal hostnames before fetching. Runs inside ephemeral Apify Cloud containers with zero publisher backend servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/saas-status-radar-mcp](https://apify.com/geetesh-gupta/saas-status-radar-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
