# Changelog

All notable changes to **RBAC-Scoped Read-Only MCP Server (`gg_rbac_mcp_server`)** are documented here.

## [17.0 / 18.0 / 19.0 — 1.0.0] - 2026-12-26

### Changed
- Standardized Odoo Apps Store one-time pricing to **EUR 149** per major Odoo version (`OPL-1`).
- Added Odoo `17.0` release branch & deterministic package (`<tree>` / `tree,form` XML compatibility) alongside `18.0` and `19.0` (`formatted_read_group` & `models.Constraint`).
- Upgraded `static/description/index.html`, crisp `128x128` icon, `560x280` banner, full `HLD.md`/`LLD.md`/`TEST_CASES.md`, store screenshots, and interactive demo walkthrough.
- Expanded automated test suite to 18 passing tests (`OMCP-001` through `OMCP-017`).

## [18.0.1.0.0] - 2026-12-25

### Added
- Strictly read-only MCP JSON-RPC 2.0 endpoint at `POST /gg_mcp/v1` (protocol `2025-03-26`).
- Pure-Python security core (`gg_rbac_mcp_server/lib/`) with zero Odoo or external PyPI dependencies (`token_auth.py`, `policy_enforcer.py`, `mcp_protocol.py`).
- Odoo ORM models: `gg.mcp.token`, `gg.mcp.policy`, and append-only `gg.mcp.audit.log`.
- Live Odoo 18.0 & 19.0 Docker verification workflow and real Odoo 18 UI screenshots.
