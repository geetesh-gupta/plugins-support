# Marketplace & App Store Intel MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.015%20%2F%20app--report-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** for normalized competitive intelligence across four major software marketplaces:

- **JetBrains Marketplace** (`JETBRAINS`)
- **Atlassian Marketplace** (`ATLASSIAN`, including Forge vs unmigrated Connect hosting detection)
- **Chrome Web Store** (`CHROME`)
- **Shopify App Store** (`SHOPIFY`, JSON-LD + pricing tiers)

- **Actor Slug:** `marketplace-intel-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/marketplace-intel-mcp](https://apify.com/geetesh-gupta/marketplace-intel-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--marketplace-intel-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/marketplace-intel-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.015` per `app-report` (`$15.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `app-report` | **$0.015** / report (`$15.00 / 1,000`) | Once per successfully returned normalized `AppIntelReport` |

`404` not-found responses, `429` rate-limit responses, and invalid input/validation errors incur **$0**.

## MCP Standby Usage

Connect your MCP client to `https://geetesh-gupta--marketplace-intel-mcp.apify.actor/mcp` (with `Authorization: Bearer <APIFY_API_TOKEN>`) or via the Apify MCP proxy (`https://mcp.apify.com/?actors=geetesh-gupta/marketplace-intel-mcp`).

### Tools

- **`search_marketplace_apps`**: Search a specific marketplace (`store`: `JETBRAINS` | `ATLASSIAN` | `CHROME` | `SHOPIFY`, `query`, optional `limit` 1–50).
- **`get_app_intel`**: Retrieve a normalized `AppIntelReport` for a specific listing (`store`, `appId` — plugin ID, addon key, extension ID, or Shopify handle).
- **`find_weak_incumbents`**: Scan one or more `stores` for a `query` with optional `minInstalls`, `maxRating` (0–5; stale apps are still included), and `limit` (1–50) to surface stale or poorly rated incumbents.

## Batch Mode Input

```json
{
  "action": "find_weak_incumbents",
  "stores": ["JETBRAINS", "ATLASSIAN", "CHROME", "SHOPIFY"],
  "query": "json",
  "limit": 10,
  "minInstalls": 1000,
  "maxRating": 4.2
}
```

Batch runs push normalized, `(store, appId)`-deduplicated `AppIntelReport` records to the default Apify Dataset.

## Output Schema (`AppIntelReport`)

- `store`: `JETBRAINS` | `ATLASSIAN` | `CHROME` | `SHOPIFY`
- `appId`, `name`, `vendor`, `url`, optional sanitized `description`
- `pricingModel`: `FREE` | `FREEMIUM` | `PAID` | `UNKNOWN` (plus optional `priceSummary`)
- `installsOrDownloads`, `ratingAverage`, `ratingCount`
- `lastUpdatedIso`, `daysSinceLastUpdate`, `isLikelyAbandoned` (`daysSinceLastUpdate > 365`)
- `weaknessScore` (0–100) and `recentNegativeThemes`
- `rawMetadataSummary`: normalized scalar metadata (e.g., Atlassian Forge vs Connect hosting signals)

## Security, SSRF Protection & Privacy

All outbound HTTP requests fetch **public marketplace listings only** with strict SSRF protection, sanitized HTML/entity-decoded text output, and transparent `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)` identification. Runs execute inside ephemeral Apify Cloud containers governed by your Apify account with zero publisher backend servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/marketplace-intel-mcp](https://apify.com/geetesh-gupta/marketplace-intel-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
