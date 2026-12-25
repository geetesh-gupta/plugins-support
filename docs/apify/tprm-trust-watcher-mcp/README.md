# SaaS Trust Center & Subprocessor TPRM Watcher MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.015%20%2F%20tprm--check-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** to audit SaaS vendor trust centers, extract subprocessors, detect compliance certifications, flag high-risk jurisdictions, and diff changes over time.

- **Actor Slug:** `tprm-trust-watcher-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/tprm-trust-watcher-mcp](https://apify.com/geetesh-gupta/tprm-trust-watcher-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--tprm-trust-watcher-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/tprm-trust-watcher-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.015` per `tprm-check` (`$15.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `tprm-check` | **$0.015** / call (`$15.00 / 1,000`) | Once per successful `audit_vendor_trust` or `diff_subprocessors` call |

SSRF rejections, invalid URLs, and upstream HTTP `4xx`/`5xx` failures preserve existing baselines and incur **$0**.

## MCP Tools (`/mcp`)

- **`audit_vendor_trust`**: Fetches a public vendor trust center or subprocessor page, identifies the trust center provider (`Vanta`, `Drata`, `SafeBase`, `Whistic`, `OneTrust`, or `Custom`), detects compliance certifications (`SOC2_TYPE_I`, `SOC2_TYPE_II`, `ISO_27001`, `ISO_27701`, `HIPAA`, `PCI_DSS`, `GDPR`, `FEDRAMP`), extracts and deduplicates subprocessors (HTML tables with list fallback), and flags high-risk jurisdictions.
- **`diff_subprocessors`**: Audits a vendor page and compares subprocessors and certifications against caller-supplied `previousReportJson` or a persisted Apify Key-Value Store baseline (`ApifyKvTrustBaselineStore`).

## Security, SSRF Protection & Privacy

All URLs and redirects are validated before network I/O to block private/reserved IPv4 & IPv6 ranges (RFC 1918, loopback, link-local, metadata endpoints), `localhost`, and non-HTTP(S) schemes. Optional baseline reports reside **exclusively inside the caller's own Apify Key-Value Store** (never on publisher servers), or can be bypassed with `previousReportJson`. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/tprm-trust-watcher-mcp](https://apify.com/geetesh-gupta/tprm-trust-watcher-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
