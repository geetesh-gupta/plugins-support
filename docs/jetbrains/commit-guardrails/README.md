# Commit Guardrails

![Live](https://img.shields.io/badge/status-live-0E8A16)
![Marketplace](https://img.shields.io/badge/marketplace-JetBrains-6B57FF)
![Pricing](https://img.shields.io/badge/pricing-freemium-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Offline pre-commit guardrails featuring interactive `NOCOMMIT`/`TEMP` alerts, local secret/PII leak blocking, and configurable on-save header placeholder updates.

- **Marketplace Listing:** [plugins.jetbrains.com/plugin/37747-commit-guardrails](https://plugins.jetbrains.com/plugin/37747-commit-guardrails)
- **Publisher:** Geetesh Gupta ([Vendor Profile](https://plugins.jetbrains.com/vendor/geetesh-gupta-org))
- **Pricing:** Freemium
- **Compatibility:** JetBrains Platform `2025.1` (`251`) and newer

## Key Features

- Interactive pre-commit popup alerts for comment markers (`NOCOMMIT`, `TEMP`, `WARN-COMMIT`).
- Built-in offline high-entropy & regex secret/API-key/PII leak blocker before `git commit`.
- Configurable on-save placeholder replacements (`@lastUpdated`, `@modifiedBy`).
- Shareable team rules via `.commit-guardrails.yaml` in version control.

## Setup

### Install from JetBrains Marketplace

1. Open **Settings / Preferences -> Plugins -> Marketplace**.
2. Search for **Commit Guardrails**.
3. Click **Install** and restart your IDE if prompted.

### Offline / Air-Gapped Install

1. Download the plugin archive from [the JetBrains Marketplace listing](https://plugins.jetbrains.com/plugin/37747-commit-guardrails).
2. Open **Settings / Preferences -> Plugins -> Gear icon -> Install Plugin from Disk...**.
3. Select the downloaded `.zip` file and restart the IDE.

## Privacy & Zero Telemetry

All secret/PII scanning and pre-commit checks run **100% locally** with zero network egress and zero telemetry. Detected secret values are masked rather than sent anywhere or written raw to logs. See [PRIVACY.md](../../../PRIVACY.md#31-jetbrains-marketplace-offline-ide-plugins).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **JetBrains Overview:** [docs/jetbrains/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) (select `[JetBrains] Commit Guardrails`)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
