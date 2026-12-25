# AI Search, `llms.txt` & Technical SEO Auditor MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.005%20%2F%20seo--audit-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** evaluating AI search readiness, 16-bot `robots.txt` matrices, `llms.txt` presence/drafting, JSON-LD structured data, and technical SEO signals.

- **Actor Slug:** `ai-search-seo-auditor-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/ai-search-seo-auditor-mcp](https://apify.com/geetesh-gupta/ai-search-seo-auditor-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--ai-search-seo-auditor-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/ai-search-seo-auditor-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.005` per `seo-audit` (`$5.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `seo-audit` | **$0.005** / call (`$5.00 / 1,000`) | Once per valid public URL audited or `llms.txt` draft generated |

Invalid URLs and SSRF-blocked inputs are rejected before network I/O and incur **$0**.

## Key Features & MCP Tools (`/mcp`)

- **16-Bot `robots.txt` AI Access Matrix:** Evaluates crawl access across 16 AI crawlers and search bots.
- **`llms.txt` Auditing & Drafting:** Detects `/llms.txt` while rejecting HTTP 200 HTML soft-404 pages, and drafts spec-compliant Markdown from HTML metadata, headings, internal links, and sitemap URLs.
- **Structured Data & Technical SEO:** Validates `<script type="application/ld+json">` (`@type` list, valid vs invalid counts), canonical link, `<title>`, meta description, Open Graph, Twitter Card, `html[lang]`, and `H1`–`H3` hierarchy.
- **AI Search Readiness Score (0–100, `A+`–`F`):** Deterministic rubric combining AI bot crawlability, `llms.txt`, JSON-LD, meta/canonical/social signals, and heading structure.
- **`audit_ai_seo`**: Full AI search readiness, 16-bot matrix, `llms.txt`, JSON-LD, and technical SEO audit.
- **`generate_llms_txt_draft`**: Generates a spec-compliant `llms.txt` Markdown draft from a public URL.

## Security, SSRF Protection & Privacy

Strict public-URL SSRF guard runs before every network fetch or `seo-audit` charge, blocking private/reserved IPv4 & IPv6 ranges and internal hostnames. Runs inside ephemeral Apify Cloud containers with zero publisher servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/ai-search-seo-auditor-mcp](https://apify.com/geetesh-gupta/ai-search-seo-auditor-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
