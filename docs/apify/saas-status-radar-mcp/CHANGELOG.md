# Changelog

All notable changes to **SaaS Status Page & Outage Intelligence MCP** (`saas-status-radar-mcp` / `@gg-tools/saas-status-radar-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- Curated 40+ SaaS provider slug catalog.
- Statuspage v2, Instatus, and RSS/Atom status adapters with normalized impact levels (`NONE`, `MINOR`, `MAJOR`, `CRITICAL`, `MAINTENANCE`, `UNKNOWN`).
- `check_saas_status` and `check_stack_health` Standby MCP tools (`/mcp`) and batch Actor mode with partial-failure isolation.
- SSRF-safe fetching and strict per-success Pay-Per-Event (`status-check`, `$0.003`) billing.
