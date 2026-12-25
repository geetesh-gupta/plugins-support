# OpenAPI & API Contract Drift Auditor MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.010%20%2F%20api--audit-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** that parses **OpenAPI 3.x** and **Swagger 2.0** specifications (JSON or YAML), resolves internal `$ref` pointers, computes a deterministic 0–100 API hygiene score, and diffs baseline vs candidate specs for breaking contract drift.

- **Actor Slug:** `openapi-drift-auditor-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/openapi-drift-auditor-mcp](https://apify.com/geetesh-gupta/openapi-drift-auditor-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--openapi-drift-auditor-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/openapi-drift-auditor-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.010` per `api-audit` (`$10.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `api-audit` | **$0.010** / call (`$10.00 / 1,000`) | Once per valid OpenAPI/Swagger hygiene audit or contract drift diff |

Invalid specs, SSRF-blocked URLs, and upstream fetch failures incur **$0**.

## Key Features & MCP Tools (`/mcp`)

- **OpenAPI 3.x & Swagger 2.0 Loader:** Supports inline JSON/YAML content or public URLs with SSRF protection, resolving internal `#/components/schemas/...` and `#/definitions/...` `$ref` references.
- **API Hygiene Score (0–100, `A`–`F`):** Evaluates security schemes, `operationId` coverage, `4xx`/`5xx` error documentation, explicit versioning, and summary/description completeness.
- **Contract Drift Classification:** Compares baseline vs candidate specs and classifies changes as `BREAKING` or `NON_BREAKING`.
- **`audit_openapi_spec`**: Audits an OpenAPI 3.x or Swagger 2.0 spec (`specContent` or `specUrl`).
- **`diff_openapi_specs`**: Diffs baseline vs candidate specs (`beforeContent`/`beforeUrl` and `afterContent`/`afterUrl`).

## Security, SSRF Protection & Privacy

SSRF guards validate every outbound spec URL and redirect before opening a socket. Inline specs are analyzed in memory inside ephemeral Apify Cloud containers and never persisted by the publisher. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/openapi-drift-auditor-mcp](https://apify.com/geetesh-gupta/openapi-drift-auditor-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
