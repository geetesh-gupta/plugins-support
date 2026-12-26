# Changelog

All notable changes to **Field-Level Security & Audit Trail Guard** (`gg_field_security_audit`) are documented here.

## [17.0 / 18.0 / 19.0 — 1.0.0] - 2026-12-26

### Changed
- Standardized Odoo Apps Store one-time pricing to **EUR 99** per major Odoo version (`OPL-1`).
- Added Odoo `17.0` release branch & deterministic package (`<tree>` / `tree,form` XML + `view_arch_patcher` `tree` parity) alongside `18.0` and `19.0` (`all_group_ids` transitive group lookup).
- Upgraded `static/description/index.html`, crisp `128x128` icon, `560x280` banner, full `HLD.md`/`LLD.md`/`TEST_CASES.md`, store screenshots, and interactive demo walkthrough.
- Expanded automated test suite to 16 passing tests (`FSA-001` through `FSA-016`).

## [18.0.1.0.0] - 2026-12-25

### Added
- Pure-Python rule engine (`lib/field_rule_engine.py`), tamper-evident audit diff engine (`lib/audit_diff_engine.py`), and XML modifier patcher (`lib/view_arch_patcher.py`).
- Odoo models `gg.field.security.rule`, append-only `gg.field.audit.log` (`action_export_csv`), and `base` mixin overriding `get_view`, `read`, and `write`.
- Real Odoo 18 Web Client screenshots, CI workflow, and deterministic packager.
