# Changelog

All notable changes to **Sitemap, Redirect Chain & Broken-Link Auditor MCP** (`sitemap-link-auditor-mcp` / `@gg-tools/sitemap-link-auditor-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- XML `<urlset>` and recursive `<sitemapindex>` parser (max depth `2`, max URLs `500`) with SSRF validation on child sitemaps and zero-charge `MalformedSitemapXmlError`.
- Manual `RedirectChainTracer` (`maxHops = 10`) with per-hop SSRF re-validation, redirect loop detection, `HEAD` to `GET` fallback on `405`, and per-hop `ttfbMs` timing.
- `LinkAuditSummarizer`, `SitemapAuditService`, dual-mode MCP entrypoint (`audit_sitemap_links`, `trace_redirect_chain`), and fair per-URL `url-check` (`$0.002`) billing.
