# Changelog

All notable changes to **Parent-Child Ticket Dependency Guard** are documented in this file.

## [1.0.0] - 2026-12-25

### Added
- Freshservice Platform v3.0 manifest with `common` SMI functions (`checkParentClosure`, `nudgeOpenChildren`, `getChildSummary`), least-privilege request templates, and `service_ticket` sidebar + `onTicketUpdate` event.
- Core dependency evaluator supporting closure blocking, exempt ticket types, admin role override, progress calculation, open-only nudging, idempotent auto-advance on final child completion, and paginated child ticket fetching (>30 children).
- Crayons v4 ticket sidebar with progress bar, color-coded child list, 1-click nudge button, and interface event interception for `ticket.closeTicketClick` and `ticket.statusChanged`.
- Self-contained vendoring of shared utilities into `server/lib/` with `scripts/sync-core.js`.
- Vitest test suite (`PCG-001` through `PCG-011`) with >=85% coverage thresholds and GitHub Actions CI workflow.
