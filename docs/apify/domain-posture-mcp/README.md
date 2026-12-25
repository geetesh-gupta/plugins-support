# Domain Security & Stack Posture MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.005%20%2F%20domain--audit-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Audit any public domain's security posture, email authentication, TLS expiry, AI crawl readiness, and tech stack in a single deterministic JSON payload. Works both as an **Apify Standby MCP Server** (`/mcp`) and as a **batch Actor**.

- **Actor Slug:** `domain-posture-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/domain-posture-mcp](https://apify.com/geetesh-gupta/domain-posture-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--domain-posture-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/domain-posture-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.005` per `domain-audit` (`$5.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `domain-audit` | **$0.005** / domain (`$5.00 / 1,000`) | Once per valid public domain audited |

Invalid hostnames, private IPs, and SSRF-blocked inputs are rejected **before** any DNS, TLS, or HTTP requests and incur **$0**.

## MCP Standby Usage

Connect your MCP client (Claude Desktop, Cursor, n8n, LangGraph, or custom agents) to `https://geetesh-gupta--domain-posture-mcp.apify.actor/mcp` (with `Authorization: Bearer <APIFY_API_TOKEN>`) or via the Apify MCP proxy (`https://mcp.apify.com/?actors=geetesh-gupta/domain-posture-mcp`).

### Tools

- **`audit_domain`**: Audits a single public domain and returns a deterministic `DomainAuditReport`.
  - Input: `{ "domain": "stripe.com" }` (URLs like `https://Example.COM:443/about` and IDNs like `münchen.de` are normalized automatically)

## Batch Mode Input

```json
{
  "domains": ["stripe.com", "cloudflare.com"]
}
```

Batch runs accept up to **100 domains** per run and isolate per-domain failures so valid domains still complete.

## Output Schema (`DomainAuditReport`)

- `domain`: normalized lowercase hostname (punycode for IDNs)
- `auditedAtIso`: ISO-8601 audit timestamp
- `dns`: `aRecords`, `mxRecords`, `spf` (`hardfail` | `softfail` | `neutral` | `none`), `dmarc` (`reject` | `quarantine` | `none` | `missing`), `caaRecords`
- `tls`: `valid`, `protocol`, `issuer`, `validToIso`, `daysUntilExpiry`
- `httpSecurity`: `finalUrl`, `statusCode`, `hsts`, `csp`, `xFrameOptions`, `xContentTypeOptions`, `referrerPolicy`, `securityScore` (0–100), `grade` (`A+`–`F`)
- `aiAndCrawl`: `robotsTxtPresent`, `llmsTxtPresent` (rejects HTML soft-404 pages), `sitemapUrls`, `blockedAiBots` (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `CCBot`)
- `techFingerprint`: `serverHeader`, `cdn` (Cloudflare, Vercel, Fastly, CloudFront, Akamai), `hostingHints`, `frameworkHints` (Next.js, Nuxt, Shopify, WordPress, Framer, Webflow)
- `warnings`: partial-degradation notices when an individual probe times out or fails

### Security Score Rubric (0–100)

| Signal | Points |
| --- | --- |
| Valid, unexpired TLS certificate | +25 |
| HSTS (`strict-transport-security`) | +20 |
| CSP (`content-security-policy`) | +20 |
| DMARC `reject` or `quarantine` | +15 |
| SPF `hardfail` or `softfail` | +10 |
| `x-content-type-options: nosniff` | +5 |
| `x-frame-options` or CSP `frame-ancestors` | +5 |

Grades: `A+` (≥95), `A` (≥85), `B` (≥70), `C` (≥55), `D` (≥40), `F` (<40).

## Security, SSRF Protection & Privacy

All inputs are validated before any outbound network I/O. Private/reserved IPv4 & IPv6 ranges (RFC 1918, loopback, link-local, metadata endpoints), `localhost`, and non-HTTP(S) schemes are blocked immediately on initial URLs and redirects with structured `SSRF_BLOCKED` errors. Execution occurs exclusively inside ephemeral Apify Cloud containers governed by your Apify account with zero publisher backend servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/domain-posture-mcp](https://apify.com/geetesh-gupta/domain-posture-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
