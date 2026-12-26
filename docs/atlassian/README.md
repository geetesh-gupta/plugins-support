# Atlassian Marketplace Apps (Pure Forge Cloud)

Zero-egress, zero-telemetry **Atlassian Forge (`Runs on Atlassian`)** apps for **Confluence Cloud** and **Jira Cloud** — authored and published independently by **Geetesh Gupta**.

- **Runtime Environment:** 100% pure Atlassian Forge (`nodejs22.x`, UI Kit 2 `render: native`) running strictly inside Atlassian Cloud
- **Privacy & Data Residency:** Zero `permissions.external` entries (zero external fetch, scripts, images, frames, styles, or fonts). All app data resides strictly inside your tenant's **Atlassian Forge Storage (`@forge/kvs`)**, inheriting Atlassian Cloud encryption and Data Residency automatically. See [PRIVACY.md](../../PRIVACY.md#36-atlassian-marketplace-pure-forge-cloud-apps--runs-on-atlassian).
- **Billing:** Handled natively via **Paid via Atlassian** (free for up to 10 users, 30-day free trial, annual billing = 10× monthly / 2 months free).
- **Support & Issues:** [Open an Issue](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) or email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for private security, privacy, or billing support.

## Apps

| App | Products | Pricing (11–100 users) | Scopes Posture | Summary | Guide | Changelog |
| --- | --- | --- | --- | --- | --- | --- |
| **Inline Comments Hub for Confluence** | Confluence Cloud | Free ≤10 users · **\$1.00/user/mo** (annual \$10/user/yr; volume discount >100) | Strictly read-only (`asUser()`) | Space & Global hubs to search, filter, age-sort, jump directly to, and export unresolved inline comments (`CONFCLOUD-36602`) with 5m cache & formula-safe CSV | [README](./inline-comments-hub/README.md) | [CHANGELOG](./inline-comments-hub/CHANGELOG.md) |
| **AI-Safe Secret & PII Guard for Jira & Confluence** | Jira Cloud + Confluence Cloud | Free ≤10 users · **\$1.50/user/mo** (annual \$15/user/yr; volume discount >100) | Strictly read-only | Real-time Rovo-Ready AI-Hygiene Score (0–100, A–F) detecting AWS/GitHub/Stripe/Slack tokens, JWTs, PEM keys, DB URIs, cards (Luhn), SSN, PAN & IBAN with redaction-first storage | [README](./ai-safe-secret-guard/README.md) | [CHANGELOG](./ai-safe-secret-guard/CHANGELOG.md) |
| **Page Expiry & Compliance Recertification Lite** | Confluence Cloud | Free ≤10 users · **\$1.25/user/mo** (annual \$12.50/user/yr; volume discount >100) | Read + rate-limited reminder comment | ISO 27001 / SOC 2 review cycles (30/90/180/365d), 1-click recertification audit log (cap 50), 7-day anti-spam daily sweep & formula-safe CSV exports | [README](./page-expiry-lite/README.md) | [CHANGELOG](./page-expiry-lite/CHANGELOG.md) |

## Installation

1. Install the app from the **Atlassian Marketplace** directly into your Jira Cloud and/or Confluence Cloud site.
2. No external API tokens, webhook URLs, or third-party servers are required — every app runs natively on Atlassian Forge.
3. Uninstalling an app removes its tenant-scoped `@forge/kvs` data per Atlassian Forge platform guarantees.

## Security & Support

- **Security & Privacy Reports:** Never paste real API keys, tokens, customer PII, or internal URLs in public GitHub issues — email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) privately (48-hour initial acknowledgement target).
- **Privacy Policy:** [PRIVACY.md](../../PRIVACY.md)
