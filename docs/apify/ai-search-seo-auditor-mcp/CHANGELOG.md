# Changelog

All notable changes to **AI Search, `llms.txt` & Technical SEO Auditor MCP** (`ai-search-seo-auditor-mcp` / `@gg-tools/ai-search-seo-auditor-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- 16-bot `robots.txt` AI access matrix analyzer (`AiBotAccessMatrix`).
- `llms.txt` auditor with HTTP 200 HTML soft-404 rejection and `generateLlmsTxtDraft` (`LlmsTxtAuditor`).
- JSON-LD structured data, technical SEO meta/OG/canonical, heading hierarchy, and deterministic 0–100 `aiSearchReadinessScore` rubric (`StructuredDataAuditor`).
- SSRF-guarded `AiSeoAuditorService` with fair `seo-audit` (`$0.005`) Pay-Per-Event charging.
- Standby MCP server (`/mcp`) exposing `audit_ai_seo` and `generate_llms_txt_draft`, plus batch Actor entrypoint.
- Apify manifests, Dockerfile, CI workflow, and offline Vitest suite (`SEO-001` through `SEO-010`).
