# Changelog

All notable changes to **OpenAPI & API Contract Drift Auditor MCP** (`openapi-drift-auditor-mcp` / `@gg-tools/openapi-drift-auditor-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- OpenAPI 3.x and Swagger 2.0 JSON/YAML loader and internal `$ref` resolver (`#/components/schemas/...` and `#/definitions/...`).
- Deterministic 0–100 API hygiene scorer (`ApiHygieneScorer`, grades `A`–`F`).
- Breaking vs non-breaking contract drift differ (`ContractDriftDiffer`).
- Dual-mode Apify Standby MCP server (`/mcp`) exposing `audit_openapi_spec` and `diff_openapi_specs`, plus batch Actor with Pay-Per-Event billing (`api-audit` at `$0.010`).
- SSRF guard enforcement before any outbound HTTP fetch.
