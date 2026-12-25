# Multi-Agent SLA Handover & Breach Attribution

![Platform](https://img.shields.io/badge/platform-Freshworks%20v3.0-25C16F)
![Products](https://img.shields.io/badge/products-Freshdesk%20%2B%20Freshservice-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%243%2Fagent%2Fmo%20(14d%20trial)%20or%20%2439%2Faccount-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Freshworks Platform v3.0 omni-app for **Freshdesk** and **Freshservice** that tracks exact business-hours holding time per group and agent across every ticket handover, excludes paused (`Pending`) intervals, detects ping-pong bounces, attributes SLA breaches to the primary contributor, and exports formula-safe CSV reports.

- **App ID:** `fw-sla-handover-tracker`
- **Publisher:** Geetesh Gupta
- **Products:** Freshdesk (`support_ticket`) and Freshservice (`service_ticket`)
- **Pricing:** $3/agent/mo (14-day free trial) or $39/account

## Key Features

- **Business-Hours & Holiday-Aware Tracking:** Calculates exact holding duration per group and agent using your configured `business_timezone`, weekly `business_schedule_json`, and `holidays_csv`.
- **Paused Status Clock Suspension:** Suspends SLA holding-time accumulation whenever a ticket enters a configured paused status (default: `3` for Pending) and resumes cleanly when work continues.
- **Ping-Pong Bounce Detection:** Flags repeated back-and-forth handovers (such as `Group A → Group B → Group A`) and tracks bounce rates across teams.
- **Primary Breach Contributor Attribution:** Attributes terminal SLA breaches to the primary contributing group/agent based on accumulated business-hours holding time, while preserving history across ticket reopens and guarding against out-of-order or duplicate webhook events.
- **Sidebar Timeline & Full-Page Analytics:** Crayons UI v4 ticket sidebar displays the per-ticket handover timeline; the full-page Attribution Dashboard aggregates per-group and per-agent holding times, handover counts, bounce rates, breach share percentages, and provides formula-safe RFC 4180 CSV export.

## Installation Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `domain` | text | *(required)* | Your `*.freshdesk.com` or `*.freshservice.com` domain (without `https://`) |
| `api_key` | text (secure) | *(required)* | Read-only Freshworks API key for optional ticket metadata refresh |
| `business_timezone` | text | `UTC` | IANA timezone or fixed UTC offset (e.g., `America/New_York`, `Asia/Kolkata`) |
| `business_schedule_json` | paragraph | Mon–Fri 09:00–17:00 | Weekly JSON schedule (`sun`–`sat`) of `{start, end}` `HH:MM` windows |
| `holidays_csv` | text | `""` | Optional comma-separated `YYYY-MM-DD` dates excluded from business hours |
| `paused_status_ids` | text | `3` | Comma-separated status IDs that pause the SLA clock (default: Pending) |
| `terminal_status_ids` | text | `4,5` | Comma-separated status IDs that finalize SLA attribution (Resolved / Closed) |

## Privacy & Data Residency

Runs **100% natively on Freshworks Platform v3.0** inside your Freshdesk / Freshservice instance. Handover segments and attribution records are stored solely in Freshworks' built-in `$db` (`ticket_sla_<id>` and bounded `sla_ticket_index`), with zero external developer backend servers and zero telemetry. Uninstalling the app removes its `$db` data automatically. See [PRIVACY.md](../../../PRIVACY.md#34-freshworks-marketplace-100-native-zero-server-apps).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **Freshworks Overview:** [docs/freshworks/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
