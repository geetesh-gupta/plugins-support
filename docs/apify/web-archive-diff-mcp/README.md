# Wayback Machine Historical Snapshot & Diff MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.015%20%2F%20archive--diff-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Query Internet Archive Wayback Machine CDX snapshots, fetch raw toolbar-free (`id_`) archived HTML, and produce deterministic semantic diffs between two historical dates over **Apify Standby MCP** (`/mcp`) or batch mode.

- **Actor Slug:** `web-archive-diff-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/web-archive-diff-mcp](https://apify.com/geetesh-gupta/web-archive-diff-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--web-archive-diff-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/web-archive-diff-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.015` per `archive-diff` (`$15.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `archive-diff` | **$0.015** / call (`$15.00 / 1,000`) | Once per successful Wayback Machine snapshot history lookup or historical semantic diff |

SSRF blocks, invalid URLs, missing diff snapshots, and upstream timeouts or HTTP errors incur **$0**.

## MCP Tools (`/mcp`)

- **`list_wayback_snapshots`**: Lists deduplicated HTTP 200 snapshots for a public URL via the Wayback CDX API, including ISO-8601 capture timestamps and raw `id_` archive URLs.
- **`diff_wayback_snapshots`**: Picks the closest snapshots to `fromDateIso` and `toDateIso`, fetches toolbar-free archived HTML, strips scripts, styles, navigation, footers, comments, and Wayback chrome (`#wm-ipp-base`, `#wm-ipp`), partitions content by headings (`h1`–`h4`), and returns added, removed, and modified sections plus capped summary bullets.

## Security, SSRF Protection & Privacy

Validates target URLs against private/reserved IPv4 & IPv6 ranges and internal hostnames before querying the public Internet Archive Wayback Machine APIs. Runs inside ephemeral Apify Cloud containers with zero publisher backend servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/web-archive-diff-mcp](https://apify.com/geetesh-gupta/web-archive-diff-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
