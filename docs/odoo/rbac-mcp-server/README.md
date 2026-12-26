# RBAC Read-Only MCP Server

![Platform](https://img.shields.io/badge/platform-Odoo%2017.0%20%7C%2018.0%20%7C%2019.0-714B67)
![Pricing](https://img.shields.io/badge/pricing-EUR%20149-1F6FEB)
![License](https://img.shields.io/badge/license-OPL--1-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Strictly read-only Model Context Protocol (MCP) JSON-RPC 2.0 endpoint (`POST /gg_mcp/v1`) for Odoo **17.0, 18.0 & 19.0** with per-model RBAC policies, Bearer token hashing, rate limiting, PII masking, and append-only audit logs.

- **Technical Name:** `gg_rbac_mcp_server`
- **Publisher:** Geetesh Gupta
- **Pricing:** **EUR 149** (~$160) one-time license per major Odoo version (`OPL-1`)
- **Compatibility:** Odoo `17.0`, `18.0`, and `19.0` (Community, Enterprise, Odoo.sh)
- **External PyPI Dependencies:** None (pure Python stdlib + Odoo core)

## Key Features

- Strictly read-only MCP JSON-RPC 2.0 endpoint at `POST /gg_mcp/v1` (protocol `2025-03-26`) exposing only `list_allowed_models`, `search_records`, `get_record`, and `aggregate_read_group`.
- SHA-256 Bearer token hashing, `hmac.compare_digest` constant-time verification, expiry/revocation checks, and thread-safe sliding-window rate limiting.
- Per-model allowlists, blocked-field stripping, domain operator allowlisting, max nesting depth limits, dotted traversal protection, and row-limit clamping.
- PII masking and secret-redacted, append-only audit log model (`gg.mcp.audit.log`).
- Administration views (`gg.mcp.token`, `gg.mcp.policy`, `gg.mcp.audit.log`) restricted to `base.group_system`.

## Setup

1. Extract `gg_rbac_mcp_server` (matching your Odoo `17.0`, `18.0`, or `19.0` series) into your Odoo `addons_path`.
2. Restart Odoo, open **Apps -> Update Apps List**, and install **RBAC Read-Only MCP Server**.
3. As an administrator (`base.group_system`), define allowed models and blocked/masked fields in `gg.mcp.policy` and issue scoped tokens in `gg.mcp.token`.
4. Point your MCP client (Claude Desktop, Cursor IDE, ChatGPT, or custom agent) at `POST /gg_mcp/v1` using the issued Bearer token.

## Privacy & Zero Telemetry

All MCP request handling, token verification, policy enforcement, and audit logging run **exclusively inside your self-hosted Odoo instance and PostgreSQL database** with zero telemetry, zero external PyPI packages, and zero egress to Geetesh Gupta. See [PRIVACY.md](../../../PRIVACY.md#32-odoo-apps-store-self-hosted-odoo-modules).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **Odoo Overview:** [docs/odoo/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
