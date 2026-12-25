# SaaS Pricing & Changelog Diff Radar MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.010%20%2F%20page--diff-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** for monitoring SaaS pricing pages, changelogs, and legal documents (ToS / Privacy Policies) with deterministic HTML normalization, multi-currency price extraction, and semantic section diffing.

- **Actor Slug:** `saas-change-radar-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/saas-change-radar-mcp](https://apify.com/geetesh-gupta/saas-change-radar-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--saas-change-radar-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/saas-change-radar-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.010` per `page-diff` (`$10.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `page-diff` | **$0.010** / call (`$10.00 / 1,000`) | Once per successful public page snapshot or semantic diff |

SSRF-blocked URLs, invalid inputs, and upstream HTTP `4xx`/`5xx` responses never overwrite the last good baseline and incur **$0**.

## Key Features

- **Deterministic HTML Normalization:** Strips scripts, styles, hidden inputs, CSRF nonces, UUID/hex session tokens, cookie/consent banners, nav/footer boilerplate, and volatile copyright year ranges so semantically identical pages produce the same SHA-256 hash.
- **Multi-Currency Price Extraction:** Extracts `$` (`USD`), `€` (`EUR`), `£` (`GBP`), `₹` (`INR`), `Free`/`$0`, and `Custom`/`Contact Sales` enterprise tiers with billing period detection (`monthly`, `yearly`, `one_time`, `usage`, `unknown`).
- **Semantic Section Diffing:** Matches sections by normalized heading (e.g., adding `v2.4.0` to a changelog never false-flags `v2.3.0`), produces concise before/after excerpts, tracks `priceChanges` (`ADDED`, `REMOVED`, `CHANGED`), and caps `summaryBullets` to protect LLM context windows.
- **Stateful & Stateless Baselines:** Stores baselines solely inside your own Apify Key-Value Store (using SHA-256 safe keys), or accepts caller-supplied `previousSnapshotJson` for 100% stateless MCP agent workflows.
- **Full UTF-8 Support:** Preserves German, Japanese, Hindi, `€`, `£`, `₹`, and other Unicode text without mojibake.

## MCP Standby Usage

Connect your MCP client to `https://geetesh-gupta--saas-change-radar-mcp.apify.actor/mcp` (with `Authorization: Bearer <APIFY_API_TOKEN>`) or via the Apify MCP proxy (`https://mcp.apify.com/?actors=geetesh-gupta/saas-change-radar-mcp`).

### Tools

- **`snapshot_page({ url, pageType? })`**: Fetches and normalizes a public page into a deterministic `NormalizedDocument`.
- **`diff_page({ url, pageType?, baselineId?, previousSnapshotJson? })`**: Computes a `SemanticDiffReport` against the stored Apify KV baseline or caller-supplied `previousSnapshotJson`.

Supported `pageType` values: `PRICING`, `CHANGELOG`, `LEGAL`, `GENERIC` (default: `GENERIC`).

## Batch Mode Input

```json
{
  "targets": [
    { "url": "https://example.com/pricing", "pageType": "PRICING" },
    { "url": "https://example.com/changelog", "pageType": "CHANGELOG", "baselineId": "weekly" }
  ]
}
```

### Dataset Output Fields

- `url`: monitored public page URL
- `pageType`: extraction hint (`PRICING`, `CHANGELOG`, `LEGAL`, `GENERIC`)
- `isInitialBaseline`: `true` when no prior baseline existed
- `hasChanges`: whether semantic content or pricing changed
- `currentHash`: SHA-256 hash of the normalized document
- `priceChanges`: structured `ADDED` / `REMOVED` / `CHANGED` price deltas
- `summaryBullets`: concise change bullets capped for LLM context windows

## Security, SSRF Protection & Privacy

All URLs and redirects are validated before network I/O to block private/reserved IPv4 & IPv6 ranges (RFC 1918, loopback, link-local, metadata endpoints), `localhost`, and non-HTTP(S) schemes. Optional baseline snapshots reside **exclusively inside the caller's own Apify Key-Value Store** (never on publisher servers), or can be bypassed entirely with `previousSnapshotJson`. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/saas-change-radar-mcp](https://apify.com/geetesh-gupta/saas-change-radar-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
