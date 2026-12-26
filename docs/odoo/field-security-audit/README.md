# Field-Level Security & Audit Trail Guard

![Platform](https://img.shields.io/badge/platform-Odoo%2017.0%20%7C%2018.0%20%7C%2019.0-714B67)
![Pricing](https://img.shields.io/badge/pricing-EUR%2099-1F6FEB)
![License](https://img.shields.io/badge/license-OPL--1-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Fine-grained group-based field visibility, read-only enforcement, masking, and tamper-evident hash-chained audit logging for Odoo **17.0, 18.0 & 19.0**.

- **Technical Name:** `gg_field_security_audit`
- **Publisher:** Geetesh Gupta
- **Pricing:** **EUR 99** (~$108) one-time license per major Odoo version (`OPL-1`)
- **Compatibility:** Odoo `17.0`, `18.0`, and `19.0` (Community, Enterprise, Odoo.sh)
- **External PyPI Dependencies:** None (pure Python stdlib + Odoo core)

## Key Features

- Deterministic precedence rule engine (`HIDDEN > READONLY > MASKED > FULL`) with superuser anti-lockout (`apply_to_admin`) and protected internal models.
- Automatic Odoo 17/18/19 view XML modifier patching (`invisible="1"`, `column_invisible="1"` across `<tree>` and `<list>`, `readonly="1"`) combined with server-side RPC `read` redaction and `write` guards.
- Append-only, tamper-evident audit trail (`gg.field.audit.log`) using chained SHA-256 hashes over masked before/after diffs (scalars, booleans, Many2one tuples/dicts).
- Built-in formula-injection-safe RFC 4180 CSV export (`action_export_csv`).
- Db-scoped lock-guarded rule cache with O(1) fast no-op for unconfigured models.

## Setup

1. Extract `gg_field_security_audit` (matching your Odoo `17.0`, `18.0`, or `19.0` series) into your Odoo `addons_path`.
2. Restart Odoo, open **Apps -> Update Apps List**, and install **Field-Level Security & Audit Trail Guard**.
3. As an administrator (`base.group_system`), create field rules in `gg.field.security.rule` targeting specific models, fields, and user groups.
4. Review immutable change logs and export formula-safe CSV reports from `gg.field.audit.log`.

## Privacy & Zero Telemetry

All field-level access checks, masking, audit hashing, and CSV exports run **exclusively inside your self-hosted Odoo instance and PostgreSQL database** with zero telemetry, zero external PyPI packages, and zero egress to Geetesh Gupta. See [PRIVACY.md](../../../PRIVACY.md#32-odoo-apps-store-self-hosted-odoo-modules).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **Odoo Overview:** [docs/odoo/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
