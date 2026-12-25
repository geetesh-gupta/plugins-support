# JSON Browser

![Live](https://img.shields.io/badge/status-live-0E8A16)
![Marketplace](https://img.shields.io/badge/marketplace-JetBrains-6B57FF)
![Pricing](https://img.shields.io/badge/pricing-paid%20%2F%20pro%20workbench-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

100% air-gapped, Excel-grade **JSON Workbench** built directly into JetBrains IDEs with zero outbound network requests and zero telemetry.

- **Marketplace Listing:** [plugins.jetbrains.com/plugin/20013-json-browser](https://plugins.jetbrains.com/plugin/20013-json-browser)
- **Publisher:** Geetesh Gupta ([Vendor Profile](https://plugins.jetbrains.com/vendor/geetesh-gupta-org))
- **Pricing:** Paid / Pro Workbench (via JetBrains Marketplace)
- **Compatibility:** JetBrains Platform `2025.1` (`251`) and newer (`2026.3+`)

## Key Features

- **Table View 3.0 ("Excel for JSON"):** Three synchronized views (JSON, Tree, Nested Table) with inline primitive editing, double-click nested drill-down, type-aware column sorting, live filtering, per-column statistics/aggregations, bulk find & replace (literal or regex with JSON type preservation), and 1-click multi-format export (CSV, Excel/Sheets TSV, Markdown, SQL `INSERT`, Offline HTML Table).
- **1-Click Offline PII Redactor:** Locally detect and sanitize sensitive keys (plus custom keys), emails, JWTs, API tokens, Luhn-validated credit cards, SSNs, phones, and IPv4 addresses using Mask, Partial, or deterministic SHA-256 Anonymize modes.
- **Semantic JSON Diff 2.0 & VCS Compare:** Compare two JSON files, file vs. Clipboard, or modified file vs. VCS Base Revision with Ignore Keys, Array Matching by ID Key, Ignore Array Order, and export to RFC 6902 JSON Patch or Offline HTML Diff Reports.
- **JSONPath & JMESPath Query Workbench + Team Presets:** Query offline, open results straight into Table View, right-click Copy JSONPath, and share Git-friendly `.json` team query presets.
- **NDJSON / JSONL & Console Log Extractor:** Open `.jsonl`/`.ndjson` files directly into Table View and extract embedded JSON from noisy Run/Debug Console output or log lines.
- **Malformed JSON Auto-Repair:** 1-click repair for escaped log strings, comments, single quotes, Python/JS literals (`True`, `False`, `None`, `undefined`), unquoted keys, trailing commas, and truncated payloads.
- **Bidirectional Format Converter:** Offline conversion to/from YAML, TOML, XML (XXE-hardened), Java `.properties`, Base64, and Interactive HTML.
- **Offline JWT Inspector:** Decode raw, `Bearer`, or embedded JWTs locally with UTC timestamps and expiry status.
- **5-Language Typed Model Codegen:** Generate Java Records (Jackson), Kotlin Data Classes (`@Serializable`), TypeScript Interfaces, Go Structs, and Python Dataclasses.
- **JSON Schema Draft 2020-12 & Mock Generator:** Infer schemas, validate offline, and generate deterministic single or N-row mock JSON datasets straight into Table View.
- **Payload Profiler:** Exact UTF-8 byte totals, nesting depth, node counts, and Top-20 heaviest JSONPath subtrees.

## Setup

### Install from JetBrains Marketplace

1. Open **Settings / Preferences -> Plugins -> Marketplace**.
2. Search for **JSON Browser**.
3. Click **Install** and restart your IDE if prompted.

### Offline / Air-Gapped Install

1. Download the plugin archive from [the JetBrains Marketplace listing](https://plugins.jetbrains.com/plugin/20013-json-browser).
2. Open **Settings / Preferences -> Plugins -> Gear icon -> Install Plugin from Disk...**.
3. Select the downloaded `.zip` file and restart the IDE.

## Privacy & Zero Telemetry

JSON Browser is **100% air-gapped** and executes exclusively on your local workstation with zero outbound network calls, zero telemetry, XXE-hardened XML parsing, and JetBrains License Vault / offline `LicensingFacade` compatibility. See [PRIVACY.md](../../../PRIVACY.md#31-jetbrains-marketplace-offline-ide-plugins).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **JetBrains Overview:** [docs/jetbrains/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) (select `[JetBrains] JSON Browser`)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
