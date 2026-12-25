# JetBrains Marketplace Plugins

Zero-telemetry plugins for IntelliJ IDEA, PyCharm, WebStorm, GoLand, Rider, PhpStorm, CLion, DataGrip, and Android Studio — published independently by **Geetesh Gupta**.

- **Vendor Profile:** [plugins.jetbrains.com/vendor/geetesh-gupta-org](https://plugins.jetbrains.com/vendor/geetesh-gupta-org)
- **Privacy & Data Residency:** All published plugins contain zero telemetry and zero analytics and make zero calls to publisher servers. Five plugins run 100% locally/air-gapped; **MongoDB Browser** connects exclusively to user-configured MongoDB endpoints. Commercial/trial licensing uses JetBrains' built-in offline `LicensingFacade`. See [PRIVACY.md](../../PRIVACY.md#31-jetbrains-marketplace-offline-ide-plugins).
- **Support & Issues:** [Open a JetBrains Issue](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) (label: `store:jetbrains`) or email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com).

## Published Plugins

| Product | Status | Pricing | Store | Guide | Changelog |
| --- | --- | --- | --- | --- | --- |
| **ConfigShift Pro** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Freemium | [Listing](https://plugins.jetbrains.com/plugin/37746-configshift-pro) | [README](./configshift-pro/README.md) | [CHANGELOG](./configshift-pro/CHANGELOG.md) |
| **Commit Guardrails** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Freemium | [Listing](https://plugins.jetbrains.com/plugin/37747-commit-guardrails) | [README](./commit-guardrails/README.md) | [CHANGELOG](./commit-guardrails/CHANGELOG.md) |
| **Direnv Vault Pro** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Paid (14d trial) | [Listing](https://plugins.jetbrains.com/plugin/37748-direnv-vault-pro) | [README](./direnv-vault-pro/README.md) | [CHANGELOG](./direnv-vault-pro/CHANGELOG.md) |
| **SQLFluff Studio Pro** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Freemium | [Listing](https://plugins.jetbrains.com/plugin/37749-sqlfluff-studio-pro) | [README](./sqlfluff-studio-pro/README.md) | [CHANGELOG](./sqlfluff-studio-pro/CHANGELOG.md) |
| **JSON Browser** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Paid / Pro Workbench | [Listing](https://plugins.jetbrains.com/plugin/20013-json-browser) | [README](./json-browser/README.md) | [CHANGELOG](./json-browser/CHANGELOG.md) |
| **MongoDB Browser** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Free | [Listing](https://plugins.jetbrains.com/plugin/20002-mongo-db-browser) | [README](./mongodb-browser/README.md) | [CHANGELOG](./mongodb-browser/CHANGELOG.md) |

## General Installation Notes

- **Marketplace Install:** In your JetBrains IDE, open **Settings / Preferences -> Plugins -> Marketplace**, search by plugin name (note: search **"Mongo DB Browser"** for MongoDB Browser), click **Install**, and restart if prompted.
- **Offline / Air-Gapped Install:** Download the signed `.zip` archive from the JetBrains Marketplace listing page, then use **Settings / Preferences -> Plugins -> Gear icon -> Install Plugin from Disk...**.
- **Compatibility:** JetBrains Platform `2025.1` (`251`) and newer for the offline workbench plugins; check the Marketplace versions tab for **MongoDB Browser**.

## Maintainer Note

Consolidating older standalone repositories into this hub? See [LEGACY_REPO_REDIRECT.md](./LEGACY_REPO_REDIRECT.md) for the archive redirect banner snippet and checklist.
