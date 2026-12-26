# Changelog — Inline Comments Hub for Confluence

## [1.0.0] - 2026-12-26

### Added
- Space Page (`inline-comments-space-hub`) and Global Page (`inline-comments-global-hub`) modules built with Forge UI Kit 2 (`render: native`) on `nodejs22.x`.
- Permission-safe `asUser()` Confluence API v2 scanning with automatic `403 Forbidden` skip, bounded concurrency (`5`), 18-second time-budget guard, **Load More** cursor continuation, and 5-minute `@forge/kvs` caching.
- KPI summary cards (`Open`, `> 7 Days`, `> 30 Days`, `Pages Affected`), live search, author/age filters, sorting (`Oldest`, `Newest`, `Page Title`), and direct jump-to-comment links.
- Formula-injection-neutralized RFC 4180 CSV export (`exportInlineCommentsCsv`) and native Atlassian Marketplace license gating.
- 100% `Runs on Atlassian` zero-external-egress manifest posture.
