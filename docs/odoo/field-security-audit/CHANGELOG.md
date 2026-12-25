# Changelog

All notable changes to **Field-Level Security & Audit Trail Guard** (`gg_field_security_audit`) are documented in this file.

## [18.0.1.0.0] - 2026-12-25

### Added
- Pure-Python rule engine (`lib/field_rule_engine.py`) with deterministic `HIDDEN > READONLY > MASKED > FULL` precedence, superuser anti-lockout (`apply_to_admin`), protected internal models (`gg.field.security.rule`, `gg.field.audit.log`), O(1) `ActiveModelIndex`, RPC write validation, and non-mutating read redaction.
- Pure-Python tamper-evident audit diff engine (`lib/audit_diff_engine.py`) supporting scalars, booleans, Many2one `(id, name)` tuples/dicts, no-op skipping, masking before hashing, chained SHA-256 hashes, and formula-safe RFC 4180 CSV export.
- Pure-Python Odoo 18/19 XML modifier patcher (`lib/view_arch_patcher.py`) injecting `invisible="1"`, `column_invisible="1"` (list), and `readonly="1"` with O(1) fast no-op when unconfigured.
- Odoo models `gg.field.security.rule` (db-scoped lock-guarded cache), append-only `gg.field.audit.log` (`write`/`unlink` raise `AccessError`, `action_export_csv`), and `base` mixin overriding `get_view`, `read`, and `write`.
- Odoo 18/19 `<list>` and `<form>` views, ACLs (`ir.model.access.csv`), store assets (`icon.png`, `banner.png`, `index.html`), real Odoo 18 Web Client screenshots (`screen_01_rules.png`, `screen_02_rule_form.png`, `screen_03_audit_trail.png`), CI workflow, and deterministic packager (`scripts/validate_and_package.py`).
- SEO-optimized Apps Store metadata (`name`, `summary`, `description`, `images`) and rich standalone store listing (`static/description/index.html`).
- Full TDD test suite (`FSA-001` through `FSA-013`).
