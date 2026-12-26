# Active Session & Idle Timeout Security Monitor

![Platform](https://img.shields.io/badge/platform-Odoo%2017.0%20%7C%2018.0%20%7C%2019.0-714B67)
![Pricing](https://img.shields.io/badge/pricing-EUR%2079-1F6FEB)
![License](https://img.shields.io/badge/license-OPL--1-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Per-group idle timeouts, absolute session lifetimes, concurrent session caps, privacy-safe active session monitoring, and 1-click session revocation for Odoo **17.0, 18.0 & 19.0**.

- **Technical Name:** `gg_session_security_guard`
- **Publisher:** Geetesh Gupta
- **Pricing:** **EUR 79** (~$86) one-time license per major Odoo version (`OPL-1`)
- **Compatibility:** Odoo `17.0`, `18.0`, and `19.0` (Community, Enterprise, Odoo.sh)
- **External PyPI Dependencies:** None (pure Python stdlib + Odoo core)

## Key Features

- Per-group session security policies (`gg.session.policy`): idle timeout (minutes), max absolute lifetime (hours), concurrent session cap, concurrency strategy (`REVOKE_OLDEST` / `BLOCK_NEW`), and exempt route prefixes.
- Strictest-policy resolution across overlapping user security groups (`BLOCK_NEW` wins tie-breaks; minimum positive timeout/cap wins), supporting transitive group resolution (`all_group_ids` / `group_ids` / `groups_id`).
- Privacy-safe active session registry (`gg.user.session`): SHA-256 hashed session IDs (raw cookies are never stored), masked IPv4 `/24` and IPv6 `/48` addresses, and User-Agent summaries capped at 64 characters.
- `ir.http._authenticate` enforcement hook with route exemptions and 60-second heartbeat write throttling to minimize database churn.
- 1-click **Force Logout** on session rows and **Revoke All Sessions** smart button on `res.users`, restricted to `base.group_system`.

## Setup

1. Extract `gg_session_security_guard` (matching your Odoo `17.0`, `18.0`, or `19.0` series) into your Odoo `addons_path`.
2. Restart Odoo, open **Apps -> Update Apps List**, and install **Active Session & Idle Timeout Security Monitor**.
3. As an administrator (`base.group_system`), configure group session policies in `gg.session.policy`.
4. Monitor and revoke active sessions from `gg.user.session` or from a user's form view.

## Privacy & Zero Telemetry

All session policy evaluation, hashing, IP masking, and revocation happen **exclusively inside your self-hosted Odoo instance and PostgreSQL database** with zero telemetry, zero external PyPI packages, and zero egress to Geetesh Gupta. Raw session cookies are never persisted. See [PRIVACY.md](../../../PRIVACY.md#32-odoo-apps-store-self-hosted-odoo-modules).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **Odoo Overview:** [docs/odoo/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
