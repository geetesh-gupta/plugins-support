# Changelog

All notable changes to **Active Session & Idle Timeout Security Monitor** (`gg_session_security_guard`) are documented here.

## [17.0 / 18.0 / 19.0 — 1.0.0] - 2026-12-26

### Changed
- Standardized Odoo Apps Store one-time pricing to **EUR 79** per major Odoo version (`OPL-1`).
- Added Odoo `17.0` release branch & deterministic package (`<tree>` / `tree,form` XML + `check_access_rights` fallback) alongside `18.0` and `19.0` (`all_group_ids` transitive group lookup & `models.Constraint`).
- Upgraded `static/description/index.html`, crisp `128x128` icon, `560x280` banner, full `HLD.md`/`LLD.md`/`TEST_CASES.md`, store screenshots, and interactive demo walkthrough.
- Expanded automated test suite to 15 passing tests (`SSG-001` through `SSG-015`).

## [18.0.1.0.0] - 2026-12-25

### Added
- Pure-Python session security policy engine (`gg_session_security_guard/lib/session_policy_engine.py`).
- Per-group session policies (`gg.session.policy`), privacy-safe active session registry (`gg.user.session`), `ir.http._authenticate` enforcement hook, 1-click Force Logout, and Revoke All Sessions smart button on `res.users`.
- Real Odoo 18 Web Client screenshots, CI workflow, and deterministic packager.
