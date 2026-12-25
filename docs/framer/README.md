# Framer Marketplace Plugins

Zero-telemetry, browser-local productivity, QA, backup, and bulk-sync plugins for **Framer** — authored and published independently by **Geetesh Gupta**.

- **Runtime Environment:** Inside the Framer Editor plugin iframe (100% browser-local execution)
- **Privacy & Data Residency:** All CMS collections, schemas, snapshots, canvas nodes, and exported CSV/HTML/JSON files are processed **100% locally in your browser**. Zero site or CMS content is ever uploaded to publisher servers or analytics services. See [PRIVACY.md](../../PRIVACY.md#33-framer-marketplace-browser-local-framer-plugins).
- **Licensing (Polar.sh):** Zero-backend license validation powered by Polar.sh directly from the browser (`POST https://api.polar.sh/v1/customer-portal/license-keys/validate`). Only your license key and organization ID (plus optional `benefit_id` / `activation_id`) are sent when activating or verifying a Pro license, with a **7-day offline grace period** cached in browser `localStorage` (`VALID` / `OFFLINE_GRACE` / `EXPIRED` / `FREE_PREVIEW`). Zero site or CMS data is ever included.
- **Static Asset Hosting:** Hosted as static bundles on Cloudflare Pages / GitHub Pages (zero backend servers, zero databases).
- **Support & Issues:** [Open an Issue](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) or email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for private security, privacy, or billing support.

## Plugins

| Plugin | Plugin ID | Modes | Pricing | Summary | Guide | Changelog |
| --- | --- | --- | --- | --- | --- | --- |
| **CMS Snapshot Backup & Rollback Vault** | `cms-backup-vault` | `canvas`, `configureManagedCollection` | Free / Pro ($29 one-time or $9/mo) | Tamper-evident `.framer-vault.json` snapshots with SHA-256 verification, schema drift warnings, diff preview & 1-click selective rollback | [README](./cms-backup-vault/README.md) | [CHANGELOG](./cms-backup-vault/CHANGELOG.md) |
| **Pre-Publish Agency QA Gate** | `agency-qa-gate` | `canvas` | Free / Pro ($29 one-time) | Deterministic pre-publish audits across 8 rule families (`SEO-001`–`PERF-001`), WCAG 2.1 contrast math, 1-click Jump to Node & XSS-safe HTML/CSV QA Certificates | [README](./agency-qa-gate/README.md) | [CHANGELOG](./agency-qa-gate/CHANGELOG.md) |
| **Lossless Bulk CMS CSV / JSON Diff & Sync** | `cms-bulk-sync` | `canvas`, `configureManagedCollection` | Free / Pro ($19 one-time or $9/mo) | Lossless RFC 4180 CSV & UTF-8 JSON export, strict type validation, conflict modes, partial-column update safety, saved presets & slug auto-sanitization | [README](./cms-bulk-sync/README.md) | [CHANGELOG](./cms-bulk-sync/CHANGELOG.md) |

## General Usage Notes

1. Open your Framer project and launch the plugin from the **Plugins** menu (or from a Managed Collection configuration flow for plugins supporting `configureManagedCollection`).
2. All Free-tier features work immediately with no account, login, or license key required.
3. To unlock Pro features, purchase a license via Polar.sh and paste your license key into the plugin's **License** panel.
4. License activation validates directly against Polar.sh and caches only non-sensitive status metadata in browser `localStorage` so the plugin continues working offline for up to 7 days.

## Security & Support

- **Security & Billing Reports:** Never post real license keys, API keys, passwords, or customer PII in public issues — email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) directly (48-hour initial acknowledgement target for security reports).
- **Privacy Policy:** [PRIVACY.md](../../PRIVACY.md)
