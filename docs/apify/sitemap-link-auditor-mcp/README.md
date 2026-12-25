# Sitemap, Redirect Chain & Broken-Link Auditor MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.002%20%2F%20url--check-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** that audits XML `<urlset>` sitemaps and recursive `<sitemapindex>` files, traces multi-hop redirect chains manually with per-hop TTFB timings, detects redirect loops, enforces per-hop SSRF re-validation, and summarizes broken `4xx`/`5xx` links.

- **Actor Slug:** `sitemap-link-auditor-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/sitemap-link-auditor-mcp](https://apify.com/geetesh-gupta/sitemap-link-auditor-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--sitemap-link-auditor-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/sitemap-link-auditor-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.002` per `url-check` (`$2.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `url-check` | **$0.002** / URL (`$2.00 / 1,000`) | Once per valid public URL actually checked |

Malformed sitemap XML and SSRF-blocked URLs incur **$0**.

## Key Features & MCP Tools (`/mcp`)

- **Recursive Sitemap Parser:** Parses XML `<urlset>` and `<sitemapindex>` up to depth `2` and `500` URLs with SSRF checks on child sitemaps.
- **Manual Redirect Chain Tracer:** Traces up to `10` hops with per-hop SSRF re-validation, redirect loop detection, `HEAD`-to-`GET` fallback on `405`, and per-hop `ttfbMs` timing.
- **`audit_sitemap_links`**: Audits URLs extracted from a sitemap or sitemap index and summarizes broken `4xx`/`5xx` links and redirect issues.
- **`trace_redirect_chain`**: Traces and times each redirect hop for a single public URL.

## Security, SSRF Protection & Privacy

SSRF guards re-validate **every initial URL, child sitemap URL, and redirect hop** before making a request. Runs inside ephemeral Apify Cloud containers with zero publisher backend servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/sitemap-link-auditor-mcp](https://apify.com/geetesh-gupta/sitemap-link-auditor-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
