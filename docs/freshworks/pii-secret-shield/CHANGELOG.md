# Changelog

## 1.0.0 - 2026-12-25

- Initial Platform v3.0 omni-app release for Freshdesk and Freshservice.
- Added automated `onTicketCreate` and `onConversationCreate` handlers with `AUTO_REDACT` and `ALERT_ONLY` modes.
- Added `[PII-SHIELD-AUDIT]` loop prevention, idempotent re-scans, group exclusions, and graceful 429 rate-limit logging.
- Added `redactTicketManually` and `getComplianceStats` serverless method invocations.
- Added Crayons UI v4 ticket sidebar and full-page Compliance Dashboard with formula-safe CSV export.
- Vendored zero-dependency core engine into `server/lib/` with `scripts/sync-core.js`.
