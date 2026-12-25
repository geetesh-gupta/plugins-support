# Changelog

All notable changes to **OSS Supply-Chain & CVE Risk Auditor MCP** (`supply-chain-risk-mcp` / `@gg-tools/supply-chain-risk-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- npm, PyPI, and crates.io registry clients plus OSV CVE client with 5s timeout and injectable fetchers.
- Curated top-100 typosquat checker per ecosystem and deterministic 0–100 risk scorer (`A`–`F`).
- `package.json`, `requirements.txt`, and `Cargo.toml` manifest parser with 50-package batch cap.
- Dual-mode Apify Actor (`runDualModeActor`), Standby MCP tools (`audit_package`, `audit_manifest_dependencies`), Pay-Per-Event billing (`package-audit` at `$0.005`), Apify schemas, Dockerfile, and CI workflow.
