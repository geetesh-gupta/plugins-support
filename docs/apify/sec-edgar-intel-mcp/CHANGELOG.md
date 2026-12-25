# Changelog

All notable changes to **SEC EDGAR Filings & Insider Trades MCP** (`sec-edgar-intel-mcp` / `@gg-tools/sec-edgar-intel-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- `SecEdgarClient` with cached ticker-to-CIK resolution (`company_tickers.json`), SEC-compliant `User-Agent` (`GeeteshGupta ResearchBot (geeteshgupta98@gmail.com)`), and `TokenBucketRateLimiter` (`<= 8` req/s).
- `CompanyFactsNormalizer` for annual US-GAAP XBRL revenues, net income, assets, cash, and exact YoY growth calculation.
- Resilient pure-TypeScript `Form4XmlParser` with warning emission on malformed or partial XML.
- `SecEdgarService` exposing `lookup_company_filings`, `get_financial_facts`, and `get_insider_trades` MCP tools with strict success-only Pay-Per-Event billing (`filing-lookup` at `$0.010`).
