# Direnv Vault Pro

![Live](https://img.shields.io/badge/status-live-0E8A16)
![Marketplace](https://img.shields.io/badge/marketplace-JetBrains-6B57FF)
![Pricing](https://img.shields.io/badge/pricing-paid%20(14d%20trial)-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Zero-leak offline `.envrc` loader for JetBrains IDEs with SHA-256 trust ledger, redacted logs, async WSL/macOS/Linux support, and a Visual Env Diff Inspector.

- **Marketplace Listing:** [plugins.jetbrains.com/plugin/37748-direnv-vault-pro](https://plugins.jetbrains.com/plugin/37748-direnv-vault-pro)
- **Publisher:** Geetesh Gupta ([Vendor Profile](https://plugins.jetbrains.com/vendor/geetesh-gupta-org))
- **Pricing:** Paid (14-day free trial via JetBrains Marketplace)
- **Compatibility:** JetBrains Platform `2025.1` (`251`) and newer

## Key Features

- Injects `.envrc` environment variables into Run/Debug configurations and terminals.
- SHA-256 trust ledger protecting against untrusted or tampered `.envrc` edits.
- Zero-leak logging: masks sensitive secret values in UI notifications and `idea.log` by default.
- Async debounced file watcher eliminating WSL and remote I/O UI freezes.
- Visual Env Diff Inspector comparing project overrides against the system environment.

## Setup

### Install from JetBrains Marketplace

1. Open **Settings / Preferences -> Plugins -> Marketplace**.
2. Search for **Direnv Vault Pro**.
3. Click **Install**, restart your IDE, and activate your 14-day trial or JetBrains license.

### Offline / Air-Gapped Install

1. Download the plugin archive from [the JetBrains Marketplace listing](https://plugins.jetbrains.com/plugin/37748-direnv-vault-pro).
2. Open **Settings / Preferences -> Plugins -> Gear icon -> Install Plugin from Disk...**.
3. Select the downloaded `.zip` file and restart the IDE.

## Privacy & Zero Telemetry

All `.envrc` evaluation and trust verification occur **100% locally** with zero cloud calls and zero telemetry. Commercial licensing uses JetBrains' built-in offline `LicensingFacade`. See [PRIVACY.md](../../../PRIVACY.md#31-jetbrains-marketplace-offline-ide-plugins).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **JetBrains Overview:** [docs/jetbrains/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) (select `[JetBrains] Direnv Vault Pro`)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
