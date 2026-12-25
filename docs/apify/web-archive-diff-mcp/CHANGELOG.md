# Changelog

All notable changes to **Wayback Machine Historical Snapshot & Diff MCP** (`web-archive-diff-mcp` / `@gg-tools/web-archive-diff-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- Wayback Machine CDX client with digest deduplication, ISO timestamp conversion, raw `id_` URL builder, and closest-snapshot selection.
- Cheerio + SHA-256 `HistoricalPageDiffer` stripping scripts, styles, navigation, footers, comments, and Wayback toolbar chrome (`#wm-ipp-base`, `#wm-ipp`).
- `WaybackDiffService` with SSRF guard enforcement and zero-charge error guarantees on `archive-diff` (`$0.015`).
- Dual-mode Apify Standby MCP server (`/mcp`) exposing `list_wayback_snapshots` and `diff_wayback_snapshots`, plus batch entrypoint.
