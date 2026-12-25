# Apify Store Standby MCP Actors

Dual-mode **Apify Standby MCP Servers** (`/mcp`) and **Batch Actors** with strict SSRF protection, fair Pay-Per-Event (PPE) billing, and zero publisher telemetry — authored and published independently by **Geetesh Gupta**.

- **Creator Profile:** [apify.com/geetesh-gupta](https://apify.com/geetesh-gupta)
- **Runtime Environment:** Ephemeral Apify Cloud Standby containers & batch runs governed by the caller's Apify account (`apify/actor-node:22`)
- **Billing Model:** Native Apify Pay-Per-Event (PPE) with **`$0` actor start** and Apify Store tier discounts enabled — validation, SSRF-blocked, and upstream error responses incur **`$0`**
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`
- **Privacy & Data Residency:** Zero publisher-operated backend servers, databases, or third-party telemetry. Public-data-only fetching with strict SSRF guards. See [PRIVACY.md](../../PRIVACY.md#35-apify-store-standby-mcp-actors).
- **Support & Issues:** [Open an Issue](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) or email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for private security, privacy, or billing support.

## Actors

| Actor | Slug | Pricing (PPE) | MCP Tools | Summary | Store | Guide | Changelog |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Domain Security & Stack Posture MCP** | `domain-posture-mcp` | `$0.005` / `domain-audit` (`$5.00 / 1,000`) | `audit_domain` | DNS/email posture (A, MX, SPF, DMARC, CAA), TLS expiry, 0–100 security header grade (`A+`–`F`), `robots.txt`/`llms.txt` AI crawl signals & tech stack fingerprint | [Store](https://apify.com/geetesh-gupta/domain-posture-mcp) | [README](./domain-posture-mcp/README.md) | [CHANGELOG](./domain-posture-mcp/CHANGELOG.md) |
| **SaaS Pricing & Changelog Diff Radar MCP** | `saas-change-radar-mcp` | `$0.010` / `page-diff` (`$10.00 / 1,000`) | `snapshot_page`, `diff_page` | Deterministic HTML normalization, multi-currency price extraction, heading-aligned semantic diffing & stateful Apify KV or stateless `previousSnapshotJson` baselines | [Store](https://apify.com/geetesh-gupta/saas-change-radar-mcp) | [README](./saas-change-radar-mcp/README.md) | [CHANGELOG](./saas-change-radar-mcp/CHANGELOG.md) |
| **Marketplace & App Store Intel MCP** | `marketplace-intel-mcp` | `$0.015` / `app-report` (`$15.00 / 1,000`) | `search_marketplace_apps`, `get_app_intel`, `find_weak_incumbents` | Normalized competitive intelligence across JetBrains, Atlassian (Forge vs Connect), Chrome Web Store & Shopify App Store with staleness and `weaknessScore` (0–100) | [Store](https://apify.com/geetesh-gupta/marketplace-intel-mcp) | [README](./marketplace-intel-mcp/README.md) | [CHANGELOG](./marketplace-intel-mcp/CHANGELOG.md) |

## Standby MCP Endpoints

| Actor | Standby MCP URL |
| --- | --- |
| **Domain Security & Stack Posture MCP** | `https://geetesh-gupta--domain-posture-mcp.apify.actor/mcp` |
| **SaaS Pricing & Changelog Diff Radar MCP** | `https://geetesh-gupta--saas-change-radar-mcp.apify.actor/mcp` |
| **Marketplace & App Store Intel MCP** | `https://geetesh-gupta--marketplace-intel-mcp.apify.actor/mcp` |

## Quick MCP Client Connection

All three Actors work with MCP-compatible clients (Claude Desktop, Cursor, n8n, LangGraph, and custom agents) over either the **Apify MCP proxy** or the **direct Standby `/mcp` endpoint**.

### Option 1: Apify MCP Proxy

Connect via the hosted Apify MCP proxy by passing one or more Actor slugs in the `actors` query parameter:

```text
https://mcp.apify.com/?actors=geetesh-gupta/domain-posture-mcp
```

Combine multiple Actors in a single MCP session:

```text
https://mcp.apify.com/?actors=geetesh-gupta/domain-posture-mcp,geetesh-gupta/saas-change-radar-mcp,geetesh-gupta/marketplace-intel-mcp
```

### Option 2: Direct Standby `/mcp` Endpoint

Point your MCP HTTP client directly at the Actor's Standby `/mcp` URL with your Apify API token:

```json
{
  "mcpServers": {
    "domain-posture-mcp": {
      "url": "https://geetesh-gupta--domain-posture-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <APIFY_API_TOKEN>"
      }
    }
  }
}
```

> **Security Note:** Never commit or paste your real Apify API token in public repositories or GitHub issues.

## Security, SSRF Guard & Fair-Billing Guarantees

- **Strict SSRF Guard:** Every outbound fetch validates target URLs and redirects before opening a socket — blocking private/reserved IPv4 & IPv6 ranges (RFC 1918, loopback, link-local, metadata endpoints), `localhost` / internal hostnames, and non-HTTP(S) schemes with structured `SSRF_BLOCKED` errors.
- **Public-Data-Only Fetching:** Actors only inspect publicly accessible web endpoints, DNS/TLS records, and marketplace listings, identifying honestly as `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`.
- **Fair Pay-Per-Event Billing:** Apify Store tier discounts are enabled and actor start cost is `$0`. Invalid inputs, SSRF rejections, HTTP `404`/`429`, and upstream `4xx`/`5xx` failures incur **zero** PPE charges.
- **Zero Publisher Telemetry:** Geetesh Gupta operates no external servers, databases, analytics, or tracking endpoints for these Actors.

## Security & Support

- **Security & Privacy Reports:** Never paste real API tokens, credentials, or sensitive internal URLs in public issues — email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) directly (48-hour initial acknowledgement target for security reports).
- **Privacy Policy:** [PRIVACY.md](../../PRIVACY.md#35-apify-store-standby-mcp-actors)
