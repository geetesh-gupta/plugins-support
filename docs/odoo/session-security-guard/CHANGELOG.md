# Changelog

All notable changes to **Active Session & Idle Timeout Security Monitor** (`gg_session_security_guard`) are documented in this file.

## [18.0.1.0.0] - 2026-12-25

### Added
- Pure-Python session security policy engine (`gg_session_security_guard/lib/session_policy_engine.py`) with zero Odoo imports.
- Per-group session policies (`gg.session.policy`): idle timeout minutes, max absolute session lifetime hours, concurrent session cap, concurrency strategy (`REVOKE_OLDEST` / `BLOCK_NEW`), and exempt route prefixes.
- Strictest-policy resolution across overlapping user security groups (`BLOCK_NEW` wins tie-breaks; minimum positive timeout/cap wins).
- Privacy-safe active session registry (`gg.user.session`): SHA-256 hashed session IDs (raw cookies never stored), masked IPv4 `/24` and IPv6 `/48` addresses, and summarized User-Agent strings capped at 64 characters.
- `ir.http._authenticate` enforcement hook with route exemptions and 60-second heartbeat write throttling.
- 1-click **Force Logout** on session rows and **Revoke All Sessions** smart button on `res.users`.
- Strict `base.group_system` access control (`security/ir.model.access.csv`).
- Standalone validator/packager (`scripts/validate_and_package.py`), CI workflow, Pillow-generated store assets, and TDD test suite (`SSG-001`..`SSG-013`).
- Real Odoo 18.0 Web Client screenshots (`screen_01_active_sessions.png`, `screen_02_policies.png`, `screen_03_user_revoke_button.png`), SEO-optimized Odoo Apps Store manifest metadata, and upgraded `static/description/index.html` listing.
- Replaced deprecated `check_access_rights("write")` with `check_access("write")` on `res.users.action_gg_revoke_all_sessions` for clean Odoo 18.0+ logs.
