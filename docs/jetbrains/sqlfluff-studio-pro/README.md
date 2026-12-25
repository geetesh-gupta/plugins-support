# SQLFluff Studio Pro

![Live](https://img.shields.io/badge/status-live-0E8A16)
![Marketplace](https://img.shields.io/badge/marketplace-JetBrains-6B57FF)
![Pricing](https://img.shields.io/badge/pricing-freemium-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Zero-`.tmp` in-memory stdin SQLFluff linter and auto-fixer with automatic Python venv/poetry/uv/pipx/dbt discovery and inline `Alt+Enter` quick-fixes.

- **Marketplace Listing:** [plugins.jetbrains.com/plugin/37749-sqlfluff-studio-pro](https://plugins.jetbrains.com/plugin/37749-sqlfluff-studio-pro)
- **Publisher:** Geetesh Gupta ([Vendor Profile](https://plugins.jetbrains.com/vendor/geetesh-gupta-org))
- **Pricing:** Freemium
- **Compatibility:** JetBrains Platform `2025.1` (`251`) and newer

## Key Features

- Pipes SQL buffers directly to `sqlfluff` over `stdin`/`stdout` with zero `.tmp` file pollution.
- Auto-detects local Python `venv`, `poetry`, `uv`, `pipx`, and `dbt` environments.
- Inline editor inspections, `Alt+Enter` quick-fixes, and format-on-save.
- Supports Snowflake, BigQuery, Postgres, DuckDB, T-SQL, SparkSQL, and ANSI dialects.

## Setup

### Install from JetBrains Marketplace

1. Open **Settings / Preferences -> Plugins -> Marketplace**.
2. Search for **SQLFluff Studio Pro**.
3. Click **Install** and restart your IDE if prompted.
4. Ensure `sqlfluff` is installed in your project's Python environment (or configure a custom binary path in plugin settings).

### Offline / Air-Gapped Install

1. Download the plugin archive from [the JetBrains Marketplace listing](https://plugins.jetbrains.com/plugin/37749-sqlfluff-studio-pro).
2. Open **Settings / Preferences -> Plugins -> Gear icon -> Install Plugin from Disk...**.
3. Select the downloaded `.zip` file and restart the IDE.

## Privacy & Zero Telemetry

SQLFluff Studio Pro invokes your local `sqlfluff` binary over standard streams with **zero network egress and zero telemetry**. Your SQL schemas and queries never leave your workstation. See [PRIVACY.md](../../../PRIVACY.md#31-jetbrains-marketplace-offline-ide-plugins).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **JetBrains Overview:** [docs/jetbrains/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) (select `[JetBrains] SQLFluff Studio Pro`)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
