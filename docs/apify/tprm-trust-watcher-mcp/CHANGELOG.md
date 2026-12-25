# Changelog

All notable changes to **SaaS Trust Center & Subprocessor TPRM Watcher MCP** (`tprm-trust-watcher-mcp` / `@gg-tools/tprm-trust-watcher-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- HTML table and list-fallback subprocessor extraction with normalization and deduplication.
- Compliance certification (`SOC2_TYPE_I`, `SOC2_TYPE_II`, `ISO_27001`, `ISO_27701`, `HIPAA`, `PCI_DSS`, `GDPR`, `FEDRAMP`) and trust center provider (`Vanta`, `Drata`, `SafeBase`, `Whistic`, `OneTrust`, `Custom`) detection.
- Subprocessor and certification diffing, high-risk jurisdiction alerts, and baseline persistence (`InMemoryTrustBaselineStore` and `ApifyKvTrustBaselineStore`).
- SSRF-safe fetching and Pay-Per-Event (`tprm-check` at `$0.015`) billing with zero charges on errors.
- Standby MCP endpoint (`/mcp`) exposing `audit_vendor_trust` and `diff_subprocessors`, batch mode, Apify schemas, Dockerfile, and GitHub Actions CI.
