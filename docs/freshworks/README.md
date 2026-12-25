# Freshworks Marketplace Apps

Zero-server, zero-telemetry **Freshworks Platform v3.0** apps for **Freshdesk** and **Freshservice** — authored and published independently by **Geetesh Gupta**.

- **Runtime Environment:** 100% native Freshworks Platform v3.0 serverless runtime + Crayons UI v4 components inside your Freshdesk / Freshservice instance
- **Privacy & Data Residency:** All ticket scanning, dependency checks, SLA handover tracking, and CSV exports execute strictly inside your Freshworks instance using built-in `$db` and least-privilege `config/requests.json` templates restricted to your configured Freshworks domain. Zero external developer backend servers, zero telemetry, and zero outbound calls to publisher infrastructure. See [PRIVACY.md](../../PRIVACY.md#34-freshworks-marketplace-100-native-zero-server-apps).
- **Billing:** Handled natively through Freshworks Marketplace (no external billing processor operated by Geetesh Gupta).
- **Support & Issues:** [Open an Issue](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) or email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for private security, privacy, or billing support.

## Apps

| App | App ID | Products | Pricing | Summary | Guide | Changelog |
| --- | --- | --- | --- | --- | --- | --- |
| **PII & Secret Shield** | `fw-pii-secret-shield` | Freshdesk + Freshservice | $2/agent/mo (14d trial) or $29/account | Automated `AUTO_REDACT` / `ALERT_ONLY` scanning for API keys, credentials, cards (Luhn), SSN, PAN, Aadhaar (Verhoeff), emails, phones & custom regex with Zero-Leak audit ledger and formula-safe CSV export | [README](./pii-secret-shield/README.md) | [CHANGELOG](./pii-secret-shield/CHANGELOG.md) |
| **Parent-Child Ticket Dependency Guard** | `fw-parent-child-guard` | Freshservice | $2/agent/mo (14d trial) or $29/account | Real-time closure blocking on parents with open children, exempt ticket types, admin role override, Crayons progress widget, 1-click open-child nudge, paginated fetching (>30) & optional auto-advance | [README](./parent-child-guard/README.md) | [CHANGELOG](./parent-child-guard/CHANGELOG.md) |
| **Multi-Agent SLA Handover & Breach Attribution** | `fw-sla-handover-tracker` | Freshdesk + Freshservice | $3/agent/mo (14d trial) or $39/account | Business-hours & holiday-aware holding time per group/agent, paused status clock suspension, ping-pong bounce detection, primary breach contributor attribution & formula-safe CSV analytics | [README](./sla-handover-tracker/README.md) | [CHANGELOG](./sla-handover-tracker/CHANGELOG.md) |

## Installation & Configuration

1. Install the desired app from the **Freshworks Marketplace** inside your Freshdesk or Freshservice Admin portal.
2. Enter your **Freshworks Domain** (for example, `acme.freshdesk.com` or `acme.freshservice.com`, without `https://`) and a **Secure API Key** stored in Freshworks encrypted installation parameters (`secure: true`).
3. Configure product-specific options such as operating mode (`AUTO_REDACT` vs `ALERT_ONLY`), redaction rule toggles, terminal/paused status IDs, exempt ticket types, admin override role IDs, or business-hours schedules.
4. Click **Install**. App data resides exclusively inside your instance's built-in `$db` and is automatically deleted if you uninstall the app.

## Security & Support

- **Security & Privacy Reports:** Never paste real API keys, customer PII, passwords, or ticket contents in public issues — email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) directly (48-hour initial acknowledgement target for security reports).
- **Privacy Policy:** [PRIVACY.md](../../PRIVACY.md)
