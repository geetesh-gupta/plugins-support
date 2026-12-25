# Changelog

All notable changes to **Marketplace & App Store Intel MCP** (`marketplace-intel-mcp`) will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- Marketplace adapters for JetBrains (`JETBRAINS`), Atlassian (`ATLASSIAN` with Forge vs unmigrated Connect detection), Chrome Web Store (`CHROME`), and Shopify App Store (`SHOPIFY` JSON-LD + pricing tiers).
- `OpportunityScorer` with injected `Clock`, staleness detection (`daysSinceLastUpdate > 365`), deterministic negative review theme extraction, and `weaknessScore` (0-100).
- `textSanitizer` stripping HTML tags (including entity-decoded tags), decoding HTML entities, collapsing whitespace, and truncating cleanly for LLM token efficiency.
- `MarketplaceIntelService` with Zod validation, `(store, appId)` deduplication, strict per-report `app-report` Pay-Per-Event billing (0 charges on 404/429/validation errors), and parity across Standby MCP (`POST /mcp`) and Batch Actor modes.
- Full TDD test suite (`MI-001` through `MI-014`) using mocked HTTP responses and zero live network calls.
- Apify Store artifacts (`.actor/actor.json`, `.actor/input_schema.json`, `.actor/pay_per_event.json`, `Dockerfile`).
