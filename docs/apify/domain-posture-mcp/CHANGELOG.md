# Changelog

All notable changes to **Domain Security & Stack Posture MCP** (`domain-posture-mcp` / `@gg-tools/domain-posture-mcp`) will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- Dual-mode Apify Actor (Standby MCP Server at `/mcp` and batch mode up to 100 domains per run) via `@gg-tools/apify-mcp-core`.
- DNS analyzer covering A, MX, SPF (`hardfail` / `softfail` / `neutral` / `none`), `_dmarc` (`reject` / `quarantine` / `none` / `missing`), and CAA records.
- TLS inspector and analyzer with injectable `Clock` for deterministic `daysUntilExpiry` and expired-certificate handling.
- Deterministic 0–100 `SecurityHeaderScorer` with `A+`–`F` grade mapping.
- `RobotsAndLlmsAnalyzer` extracting deduplicated `Sitemap:` URLs, blocked AI bots (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `CCBot`), and soft-404-safe `/llms.txt` detection.
- `TechFingerprinter` for CDN, hosting, and framework detection (Cloudflare, Vercel, Fastly, CloudFront, Akamai, Netlify, AWS, GitHub Pages, Fly.io, Render, Shopify, Next.js, Nuxt, WordPress, Framer, Webflow).
- Pay-per-event billing (`domain-audit` at `$0.005`) charged only after a valid `DomainAuditReport` is produced; SSRF-blocked and invalid inputs are rejected before network I/O with 0 charges.
- Non-root `myuser` multi-stage `apify/actor-node:22` `Dockerfile` and Apify Store manifests (`.actor/`).
- Automated TDD test suite (`DP-001` through `DP-014`, including ephemeral Standby MCP smoke test).
