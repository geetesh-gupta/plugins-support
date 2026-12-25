# Changelog

## 1.0.0 - 2026-12-25

### Added
- Freshworks Platform v3.0 omni-app supporting both Freshdesk (`support_ticket`) and Freshservice (`service_ticket`).
- Pure SLA handover state machine (`server/core/handoverStateMachine.js`) covering creation, group transfers, agent reassignments, pause/resume intervals, terminal breach attribution, reopen preservation, ping-pong bounce detection, metadata no-ops, and out-of-order/duplicate webhook guards (`SLA-001` through `SLA-012`).
- Attribution aggregator and formula-safe CSV exporter (`server/core/attributionAggregator.js`).
- `$db`-backed SLA service (`server/core/slaService.js`) and thin serverless entrypoint (`server/server.js`).
- Crayons UI v4 ticket sidebar timeline (`app/index.html`, `app/scripts/sidebar.js`) and full-page attribution dashboard (`app/dashboard.html`, `app/scripts/dashboard.js`).
- Vendored pure-CommonJS utilities in `server/lib/` with `scripts/sync-core.js`.
- GitHub Actions workflow calling the reusable Freshworks CI pipeline.
