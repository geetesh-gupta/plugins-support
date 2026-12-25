# Changelog

All notable changes to **Lossless Bulk CMS CSV / JSON Diff & Sync** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-25

### Added
- Lossless RFC 4180 CSV and UTF-8 JSON export preserving exact CMS field order and formula-injection neutralization.
- Automatic exact and normalized column mapping (`"Published Date"` -> `publishedDate`, `"Post Title"` -> `postTitle`) with saved Pro presets.
- Strict client-side type coercion and validation for `string`, `number`, `boolean`, `date` (ISO & US formats), `enum`, `link`, `image`, and `formattedText` with exact row number and column error reporting.
- Deterministic diff & sync planning across `UPSERT`, `CREATE_ONLY`, and `UPDATE_ONLY` conflict modes.
- Partial-column update safety so untouched CMS fields not present in the imported file are preserved.
- URL-safe slug generation and deterministic collision resolution (`-2`, `-3`, ...).
- Batched CMS writes with accurate `createdCount`, `updatedCount`, `skippedCount`, and `errors` reporting.
- Free tier (lossless CSV/JSON export + full dry-run preview + sync up to 20 rows) and Pro unlock via Polar.sh license validation (`@gg-tools/framer-core`).
- Native Framer Light/Dark theme sidebar UI (`280px` default, resizable) and `canvas` + `configureManagedCollection` modes.
