# Odoo Apps Store Modules

Zero-telemetry, zero-external-PyPI-dependency security and governance modules for **Odoo 17.0, 18.0 & 19.0** — authored and published independently by **Geetesh Gupta**.

- **License:** `OPL-1` (Odoo Proprietary License v1.0)
- **Compatibility:** Odoo `17.0`, `18.0`, and `19.0` (separate versioned branches & deterministic builds per major series)
- **Pricing Model:** One-time EUR license per major Odoo version via Odoo Apps Store
- **Runtime Dependencies:** Zero external PyPI dependencies (Python standard library + Odoo core `base` / `web` only)
- **Privacy & Data Residency:** All three modules execute **100% inside the customer's own Odoo 17/18/19 instance and PostgreSQL database** with zero telemetry, zero outbound calls to Geetesh Gupta, and zero publisher sub-processors. See [PRIVACY.md](../../PRIVACY.md#32-odoo-apps-store-self-hosted-odoo-modules).
- **Support & Issues:** [Open an Issue](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) or email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for private security, privacy, or billing support.

## Modules

| Module | Technical Name | Compatibility | Pricing (One-Time / Major Version) | License | Summary | Guide | Changelog |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **RBAC Read-Only MCP Server** | `gg_rbac_mcp_server` | Odoo 17.0 / 18.0 / 19.0 | **EUR 149** (~$160) | `OPL-1` | Strictly read-only JSON-RPC 2.0 MCP endpoint (`POST /gg_mcp/v1`) with Bearer token hashing, rate limiting, field allowlists, PII masking & append-only audit logs | [README](./rbac-mcp-server/README.md) | [CHANGELOG](./rbac-mcp-server/CHANGELOG.md) |
| **Field-Level Security & Audit Trail Guard** | `gg_field_security_audit` | Odoo 17.0 / 18.0 / 19.0 | **EUR 99** (~$108) | `OPL-1` | Group-based `HIDDEN` / `READONLY` / `MASKED` / `FULL` field policies, view patching, RPC write guards, hash-chained audit diffs & formula-safe CSV export | [README](./field-security-audit/README.md) | [CHANGELOG](./field-security-audit/CHANGELOG.md) |
| **Active Session & Idle Timeout Security Monitor** | `gg_session_security_guard` | Odoo 17.0 / 18.0 / 19.0 | **EUR 79** (~$86) | `OPL-1` | Per-group idle/absolute session timeouts, concurrent session caps, privacy-safe hashed session registry, masked IPs & 1-click Force Logout | [README](./session-security-guard/README.md) | [CHANGELOG](./session-security-guard/CHANGELOG.md) |

## General Installation Notes

1. Download the module archive matching your exact Odoo series (`17.0`, `18.0`, or `19.0`).
2. Extract the module folder into a directory included in your Odoo `addons_path`.
3. Restart Odoo, enable **Developer Mode**, and click **Apps -> Update Apps List**.
4. Search for the module name (or technical name) and click **Activate / Install**.
5. Configure security policies from **Settings** using an account in `base.group_system` (Administration / Settings).

## Security & Support

- **Security Reports:** Never post live credentials, session IDs, tokens, or customer PII in public issues — email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) directly (48-hour initial acknowledgement target).
- **Privacy Policy:** [PRIVACY.md](../../PRIVACY.md)
