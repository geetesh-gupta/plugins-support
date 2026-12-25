# Changelog

All notable changes to **RBAC-Scoped Read-Only MCP Server (`gg_rbac_mcp_server`)** are documented here.

## [18.0.1.0.0] - 2026-12-25

### Added
- Strictly read-only MCP JSON-RPC 2.0 endpoint at `POST /gg_mcp/v1` (protocol `2025-03-26`).
- Pure-Python security core (`gg_rbac_mcp_server/lib/`) with zero Odoo or external PyPI dependencies:
  - `token_auth.py`: SHA-256 Bearer token hashing, `hmac.compare_digest` verification, expiry/revocation checks, and thread-safe `SlidingWindowRateLimiter`.
  - `policy_enforcer.py`: Per-model allowlists, blocked-field stripping, domain sanitization (operator allowlist, max depth 4, blocked-field exfiltration protection, dotted traversal protection), row limit clamping, PII masking, and secret-redacted audit entry builder.
  - `mcp_protocol.py`: `McpDispatcher` exposing only `list_allowed_models`, `search_records`, `get_record`, and `aggregate_read_group`.
- Odoo ORM models: `gg.mcp.token`, `gg.mcp.policy`, and append-only `gg.mcp.audit.log`.
- Odoo 18.0/19.0 `<list>` and `<form>` views restricted to `base.group_system`.
- Full TDD unit test suite `OMCP-001` through `OMCP-014`.
- Standalone stdlib validator/packager (`scripts/validate_and_package.py`) and GitHub Actions CI workflow.
- Live Odoo 18.0 & 19.0 Docker verification workflow (`live-odoo-verify.yml`) with Playwright UI screenshot capture.
- SEO-optimized Odoo Apps Store listing metadata, real Odoo 18.0 UI screenshots (`screen_01_tokens.png`, `screen_02_policies.png`, `screen_03_audit_log.png`), quickstart guide, and FAQ in `static/description/index.html`.
