# CMS Snapshot Backup & Rollback Vault

![Platform](https://img.shields.io/badge/platform-Framer-0055FF)
![Pricing](https://img.shields.io/badge/pricing-Free%20%2F%20%2429%20one--time%20or%20%249%2Fmo-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Back up Framer CMS collections to tamper-evident local `.framer-vault.json` snapshots, inspect field-level diffs and schema drift warnings, and selectively roll back deleted or modified items with one click.

- **Plugin ID:** `cms-backup-vault`
- **Publisher:** Geetesh Gupta
- **Modes:** `canvas`, `configureManagedCollection`
- **Free Tier:** Unlimited `.framer-vault.json` snapshot downloads, SHA-256 integrity verification, diff inspection, schema drift warnings, and dry-run simulation
- **Pro Tier ($29 USD one-time or $9/mo):** 1-Click Selective Rollback / Restore and multi-collection bundle restoration in safe 50-item chunks

## Key Features

- Deterministic SHA-256 canonical JSON snapshot serialization (`schemaVersion: 1`) using the browser Web Crypto API.
- Integrity verification that rejects invalid JSON, unsupported schema versions, malformed payloads, and tampered checksums.
- Field-level diff inspection and schema drift warnings (`MISSING_FIELD`, `TYPE_CHANGED`, `NEW_FIELD`) before writing anything back to your CMS.
- Selective slug-level restore, dry-run preview mode, chunked batch writes (50 items/chunk default) with progress callbacks, and partial-failure reporting.
- Native Light/Dark 280px Framer sidebar UI with Polar.sh zero-backend licensing (`VALID`, `OFFLINE_GRACE`, `EXPIRED`, `FREE_PREVIEW`).

## Usage

1. Open **CMS Snapshot Backup & Rollback Vault** inside your Framer project.
2. Click **Create Snapshot** to download a tamper-evident `.framer-vault.json` backup directly to your local disk.
3. Import any `.framer-vault.json` file to verify its SHA-256 checksum, inspect field-level diffs, and review schema drift warnings.
4. *(Pro)* Select specific items or multi-collection bundles and run **1-Click Selective Rollback / Restore** (dry-run preview supported before applying changes).

## Privacy & Zero Telemetry

All CMS collection data, schemas, checksums, diffs, and `.framer-vault.json` snapshots stay **100% inside your browser and local disk**. Zero site or CMS content is ever uploaded to external servers or analytics services. Optional Pro license validation goes directly to Polar.sh with only your license key and organization ID (7-day `localStorage` offline grace). See [PRIVACY.md](../../../PRIVACY.md#33-framer-marketplace-browser-local-framer-plugins).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **Framer Overview:** [docs/framer/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
