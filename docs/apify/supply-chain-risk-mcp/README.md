# OSS Supply-Chain & CVE Risk Auditor MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.005%20%2F%20package--audit-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** that audits open-source packages across **npm**, **PyPI**, and **crates.io**, queries OSV advisories, checks typosquatting, and parses dependency manifests (`package.json`, `requirements.txt`, `Cargo.toml`).

- **Actor Slug:** `supply-chain-risk-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/supply-chain-risk-mcp](https://apify.com/geetesh-gupta/supply-chain-risk-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--supply-chain-risk-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/supply-chain-risk-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.005` per `package-audit` (`$5.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `package-audit` | **$0.005** / package (`$5.00 / 1,000`) | Once per valid package audited |

Invalid package specs, unsupported ecosystems, and upstream errors incur **$0**.

## Capabilities & Risk Rubric (0–100, Grades `A`–`F`)

- **Registry metadata:** npm (`registry.npmjs.org`), PyPI (`pypi.org`), and crates.io (`crates.io/api/v1/crates`).
- **OSV CVE lookup:** Queries `https://api.osv.dev/v1/query` for known advisories, severity classifications, and fixed versions.
- **Typosquat detection:** Levenshtein distance `<= 1` (excluding exact matches) against curated top-100 popular packages per ecosystem.
- **Deterministic Risk Score:** Critical CVE (`+45`), High CVE (`+30`), Medium CVE (`+15`), Low CVE (`+5`, capped), deprecated (`+30`), stale `> 730` days (`+15`), missing/unknown/unlicensed/copyleft license (`+10`), single maintainer (`+10`), typosquat suspect (`+40`). Grades: `A` (`<=15`), `B` (`<=30`), `C` (`<=50`), `D` (`<=75`), `F` (`>75`).
- **Manifest parsing (50-package batch cap):** `package.json` (`dependencies` + `devDependencies`), `requirements.txt` (exact `==` pins pass version to OSV; range specs query unpinned), and `Cargo.toml` (`[dependencies]` string and inline table entries).

## MCP Tools (`/mcp`)

- **`audit_package`**: Audits a single package by ecosystem, name, and optional version.
- **`audit_manifest_dependencies`**: Parses and audits up to 50 dependencies from `package.json`, `requirements.txt`, or `Cargo.toml`.

## Security & Privacy

Queries only public package registries and the public OSV advisory API. Executes inside ephemeral Apify Cloud containers governed by your Apify account with zero publisher backend servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/supply-chain-risk-mcp](https://apify.com/geetesh-gupta/supply-chain-risk-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
