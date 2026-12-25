# Changelog

All notable changes to **CMS Snapshot Backup & Rollback Vault** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-25

### Added
- Deterministic SHA-256 canonical JSON snapshot serialization (`schemaVersion: 1`) via Web Crypto API.
- Snapshot integrity verification rejecting invalid JSON, unsupported schema versions, malformed payloads, and tampered checksums.
- Rollback planner built on `@gg-tools/framer-core` `diffCollections` with schema drift warnings (`MISSING_FIELD`, `TYPE_CHANGED`, `NEW_FIELD`).
- Selective slug-level restore, dry-run preview mode, chunked batch writes (50 items/chunk default) with progress callbacks, and partial-failure reporting.
- Live Framer CMS SDK bridge (`FramerCmsBridge`) wrapped with strict TypeScript types.
- 280px native Light/Dark Framer sidebar UI with Polar.sh zero-backend licensing (`VALID`, `OFFLINE_GRACE`, `EXPIRED`, `FREE_PREVIEW`).
- Cloudflare Pages security headers (`public/_headers`) and static deploy config (`wrangler.toml`).
- Full TDD test suite (`CBV-001` through `CBV-012`), UI smoke tests, and manifest compliance tests.
