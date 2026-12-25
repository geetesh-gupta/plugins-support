# PII & Secret Shield

![Platform](https://img.shields.io/badge/platform-Freshworks%20v3.0-25C16F)
![Products](https://img.shields.io/badge/products-Freshdesk%20%2B%20Freshservice-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%242%2Fagent%2Fmo%20(14d%20trial)%20or%20%2429%2Faccount-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Zero-leak Freshworks Platform v3.0 omni-app for **Freshdesk** and **Freshservice** that automatically detects and redacts exposed API keys, credentials, payment cards, SSNs, PAN, Aadhaar, email addresses, phone numbers, and admin-defined custom regex patterns.

- **App ID:** `fw-pii-secret-shield`
- **Publisher:** Geetesh Gupta
- **Products:** Freshdesk (`support_ticket`) and Freshservice (`service_ticket`)
- **Pricing:** $2/agent/mo (14-day free trial) or $29/account

## Operating Modes

- **`AUTO_REDACT` (default):** Replaces detected PII and secrets in place across ticket subjects, descriptions, and replies, applies the configured redaction tag (default `pii-redacted`), and adds a private `[PII-SHIELD-AUDIT]` note summarizing rule categories and match counts (never raw values).
- **`ALERT_ONLY`:** Leaves customer text untouched and posts a private `[PII-SHIELD-AUDIT]` alert note so agents can review and redact manually.

## Supported PII & Secret Rules

| Toggle Parameter | Category | Detection Coverage |
| --- | --- | --- |
| `redact_credentials` | API Keys & Secrets | AWS keys, GitHub tokens, Stripe live keys, Slack tokens, JWTs, and PEM private keys |
| `redact_credit_cards` | Credit Cards | Luhn-validated payment card numbers (13–19 digits) |
| `redact_ssn` | US SSN | US Social Security Numbers (`XXX-XX-XXXX`) |
| `redact_pan` | India PAN | Indian Permanent Account Numbers (`AAAAA9999A`) |
| `redact_aadhaar` | India Aadhaar | Verhoeff-validated 12-digit Indian Aadhaar numbers |
| `redact_emails` | Email Addresses | Email addresses in ticket subjects, descriptions, and replies |
| `redact_phones` | Phone Numbers | International and domestic phone numbers (10–15 digits) |
| `custom_rules_json` | Custom Regex | Optional JSON array of `{"id","category","pattern"}` objects (invalid rules are ignored safely) |

## Installation Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `domain` | text | *(required)* | Your `*.freshdesk.com` or `*.freshservice.com` hostname (without `https://`) |
| `api_key` | text (secure) | *(required)* | Admin API key used strictly for redaction and private audit notes on your domain |
| `mode` | dropdown | `AUTO_REDACT` | `AUTO_REDACT` or `ALERT_ONLY` |
| `tag_name` | text | `pii-redacted` | Tag applied when sensitive data is detected |
| `redact_credentials` | checkbox | `true` | Detect API keys, tokens, JWTs, and PEM private keys |
| `redact_credit_cards` | checkbox | `true` | Detect Luhn-validated credit card numbers |
| `redact_ssn` | checkbox | `true` | Detect US Social Security Numbers |
| `redact_pan` | checkbox | `true` | Detect Indian PAN identifiers |
| `redact_aadhaar` | checkbox | `true` | Detect Verhoeff-validated Indian Aadhaar numbers |
| `redact_emails` | checkbox | `true` | Detect email addresses |
| `redact_phones` | checkbox | `true` | Detect phone numbers |
| `custom_rules_json` | paragraph | `[]` | Optional admin-defined custom regex rules (JSON array) |
| `excluded_group_ids` | text | `""` | Comma-separated numeric group IDs skipped during automatic scanning |

## Key Features

- **Automated Event Scanning:** Hooks `onTicketCreate` and `onConversationCreate` with idempotent re-scans and graceful HTTP 429 rate-limit logging.
- **Loop Prevention:** App-generated private notes carry `[PII-SHIELD-AUDIT]` and are immediately ignored by `onConversationCreate`.
- **On-Demand Backfill:** One-click **Redact Now** sidebar button backed by the `redactTicketManually` serverless method invocation.
- **Compliance Dashboard & CSV Export:** Full-page Crayons UI v4 Compliance Dashboard displaying anonymized KPIs (`date`, `ticketId`, `ruleCategory`, `count`), category breakdown, recent ledger table, and formula-safe CSV export via `getComplianceStats`.

## Privacy & Zero-Leak Guarantee

Runs **100% natively on Freshworks Platform v3.0** with zero external developer backend servers and zero telemetry. Only anonymized counters are written to Freshworks `$db` — raw secrets and PII are **never** stored in audit notes, `$db`, CSV exports, or diagnostic logs. Uninstalling the app deletes its `$db` data automatically. See [PRIVACY.md](../../../PRIVACY.md#34-freshworks-marketplace-100-native-zero-server-apps).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **Freshworks Overview:** [docs/freshworks/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
