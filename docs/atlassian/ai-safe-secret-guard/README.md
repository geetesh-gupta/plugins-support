# AI-Safe Secret & PII Guard for Jira & Confluence

**Publisher:** Geetesh Gupta · **Products:** Jira Cloud + Confluence Cloud · **Platform:** 100% Pure Atlassian Forge (`Runs on Atlassian`, zero external egress)  
**Pricing:** Free for up to 10 users · **\$1.50/user/month** (11–100 users, volume discounts above 100) · **Annual = 10× monthly** (2 months free) · 30-day free trial (Paid via Atlassian)

## Overview

Before Atlassian Rovo and AI search index your Jira issues and Confluence runbooks, **AI-Safe Secret & PII Guard** automatically detects leaked credentials and customer PII — giving admins a real-time **Rovo-Ready AI-Hygiene Score (0–100, Grade A–F)** while **never storing raw secrets**.

## Key Features

- **Zero-Leak, Redaction-First Storage:** Raw secrets never enter `@forge/kvs`, logs, UI views, or CSV exports — only masked snippets (e.g. `AKIA****3S5T`, `app_admin:****@db.host`) and non-reversible SHA-256 fingerprints are persisted.
- **Cross-Product Coverage:** Jira Issue Panel (`ai-safe-issue-panel`), Jira Admin Audit Dashboard (`ai-safe-jira-admin`), Confluence Content Byline (`ai-safe-confluence-byline`), Confluence Global Settings (`ai-safe-confluence-settings`), plus automatic Jira and Confluence Forge event triggers.
- **Built-In Detectors + Custom Rules:** AWS Access Keys, GitHub PATs, Stripe keys, Slack tokens, JWTs, PEM Private Keys, DB URIs with embedded passwords, Luhn-validated credit cards, US SSNs, Indian PANs, IBANs, optional high-entropy detection, and admin custom regex rules.
- **Remediation Lifecycle:** Remove a leaked secret and re-scan — findings automatically transition to `REMEDIATED` and lift your hygiene score; dismissed synthetic fixtures stay suppressed across edits.
- **Exclusions, Allowlists & Formula-Safe Audit CSV:** Exclude sandbox projects/spaces, allowlist test tokens, and export sanitized RFC 4180 audit CSVs.

## Permissions (Strictly Read-Only)

- `storage:app` — masked finding metadata, index keys, and admin settings in `@forge/kvs`
- `read:jira-work`, `read:page:confluence`, `read:space:confluence`, `read:confluence-content.summary`
- Zero `write:` scopes; zero `permissions.external` entries.

## Support & Privacy

- **Issues & Feature Requests:** [github.com/geetesh-gupta/plugins-support/issues](https://github.com/geetesh-gupta/plugins-support/issues)
- **Private Security Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
