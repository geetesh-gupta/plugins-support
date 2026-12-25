# Changelog

All notable changes to **FDA Recalls, Approvals & ClinicalTrials Intel MCP** (`fda-trials-intel-mcp` / `@gg-tools/fda-trials-intel-mcp`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Public documentation is hosted at [docs/apify/README.md](../README.md).

## [1.0.0] - 2026-12-25

### Added
- `OpenFdaClient` supporting drug enforcement recalls, device recalls, and Drugs@FDA lookups with Lucene query sanitization, `limit <= 100` enforcement, Class I `highSeverity` flagging, and HTTP `404` `NOT_FOUND` empty-result handling.
- `ClinicalTrialsClient` normalizing ClinicalTrials.gov API v2 `protocolSection` payloads with `status`, `phase`, and `sponsor` filtering.
- `FdaTrialsService` with strict success-only `reg-query` (`$0.010`) Pay-Per-Event billing.
- Dual-mode Apify Actor entrypoint with Standby MCP server (`/mcp`) exposing `search_fda_recalls` and `search_clinical_trials`.
