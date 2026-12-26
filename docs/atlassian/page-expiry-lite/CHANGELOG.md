# Changelog — Page Expiry & Compliance Recertification Lite

## [1.0.0] - 2026-12-26

### Added
- Confluence Content Byline (`page-expiry-byline`), Space Page (`page-expiry-space-dashboard`), and daily scheduled sweep (`daily-expiry-sweep`) built with Forge UI Kit 2 (`render: native`) on `nodejs22.x`.
- Configurable 30 / 90 / 180 / 365-day review cycles, 14-day `DUE_SOON` threshold, one-click recertification capturing reviewer identity + Confluence page version + audit note (capped at 50 entries/page).
- Anti-spam 7-day cooldown reminder comments and automatic pruning of deleted/archived pages during daily scheduled sweeps.
- Space Compliance Dashboard with Freshness %, status filters (`All`, `Expired`, `Due Soon`, `Current`, `Unassigned`), manual sweep trigger, and formula-safe ISO 27001 / SOC 2 CSV export.
- 100% `Runs on Atlassian` zero-external-egress manifest posture.
