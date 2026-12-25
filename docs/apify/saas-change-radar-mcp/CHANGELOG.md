# Changelog

All notable changes to **SaaS Pricing & Changelog Diff Radar MCP** (`saas-change-radar-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- Deterministic `HtmlNormalizer` removing scripts, styles, hidden inputs, CSRF nonces, UUID/hex session tokens, cookie/consent banners, nav/footer boilerplate, and volatile copyright year ranges while preserving full UTF-8 text.
- `PriceExtractor` supporting `$` (`USD`), `€` (`EUR`), `£` (`GBP`), `₹` (`INR`), `Free`/`$0`, and `Custom`/`Contact Sales` enterprise tiers with billing period detection (`monthly`, `yearly`, `one_time`, `usage`, `unknown`).
- `SemanticDiffer` matching sections by normalized heading, producing concise before/after excerpts, structured `priceChanges` (`ADDED`, `REMOVED`, `CHANGED`), and capped `summaryBullets`.
- `SnapshotStore` with Apify KV Store safe SHA-256 keys (`ApifyKvSnapshotStore`) and `InMemorySnapshotStore`, plus stateless `previousSnapshotJson` bypass mode.
- `ChangeRadarService` enforcing SSRF protection via `@gg-tools/apify-mcp-core` and zero-charge handling on SSRF rejections and upstream HTTP 4xx/5xx responses without overwriting stored baselines.
- Dual-mode Apify Actor (`src/main.ts`) exposing Standby MCP tools (`snapshot_page`, `diff_page`) at `/mcp` and batch processing mode.
- Apify Store artifacts (`.actor/actor.json`, `.actor/input_schema.json`, `.actor/pay_per_event.json` with `page-diff` at `$0.010`), `Dockerfile` (`apify/actor-node:22`), and unit/integration TDD test suite (`CR-001` through `CR-014`).
