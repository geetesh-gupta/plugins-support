# Changelog

All notable changes to **Domain RDAP, Registrar & Cert-Transparency Recon MCP** (`rdap-ct-recon-mcp` / `@gg-tools/rdap-ct-recon-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- RFC 9083 RDAP client (`https://rdap.org/domain/<domain>`) and `crt.sh` Certificate Transparency client.
- Deterministic domain risk analyzer (`NEWLY_REGISTERED_DOMAIN`, `EXPIRING_SOON`, `TRANSFER_UNLOCKED`, `DNSSEC_UNSIGNED`).
- Dual-mode Standby MCP server (`/mcp`) exposing `recon_domain_rdap` and `discover_subdomains_ct`, plus batch Actor entrypoint.
- Pay-Per-Event billing (`rdap-recon` at `$0.008`) with zero-charge SSRF and RDAP `404` guardrails.
- Offline Vitest suite (`RDAP-001` through `RDAP-010`).
