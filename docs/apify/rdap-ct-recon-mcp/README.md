# Domain RDAP, Registrar & Cert-Transparency Recon MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.008%20%2F%20rdap--recon-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** for **RFC 9083 RDAP** registration/registrar intelligence, **Certificate Transparency (`crt.sh`)** subdomain discovery, and deterministic domain lifecycle risk scoring.

- **Actor Slug:** `rdap-ct-recon-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/rdap-ct-recon-mcp](https://apify.com/geetesh-gupta/rdap-ct-recon-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--rdap-ct-recon-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/rdap-ct-recon-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.008` per `rdap-recon` (`$8.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `rdap-recon` | **$0.008** / call (`$8.00 / 1,000`) | Once per successful RDAP recon or `crt.sh` subdomain discovery call |

SSRF/private-IP rejections, invalid domains, and unsupported RDAP `404` TLDs incur **$0**.

## Capabilities & MCP Tools (`/mcp`)

- **RFC 9083 RDAP Recon (`rdap.org`):** Registration/expiration/last-changed dates, domain age, days until expiry, registrar `vcardArray` `fn`, statuses, transfer lock (`clientTransferProhibited`), `secureDNS.delegationSigned`, and nameservers.
- **Certificate Transparency Recon (`crt.sh`):** Deduplicated `uniqueSubdomains` and `wildcardPatterns`, `certsLast30Days` / `certsLast90Days` issuance velocity, and unique CA issuers. Gracefully degrades with `warnings[]` if `crt.sh` times out or returns 503.
- **Deterministic Risk Scoring (`LOW` / `MEDIUM` / `HIGH`):** Flags `NEWLY_REGISTERED_DOMAIN` (`ageDays < 30`), `EXPIRING_SOON` (`daysUntilExpiry < 30`), `TRANSFER_UNLOCKED`, and `DNSSEC_UNSIGNED`.
- **`recon_domain_rdap`**: Full RDAP + optional Certificate Transparency recon with lifecycle risk scoring.
- **`discover_subdomains_ct`**: Certificate Transparency subdomain and wildcard enumeration via `crt.sh`.

## Security, SSRF Protection & Privacy

Queries only public RDAP and Certificate Transparency records with SSRF guards and zero publisher servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/rdap-ct-recon-mcp](https://apify.com/geetesh-gupta/rdap-ct-recon-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
