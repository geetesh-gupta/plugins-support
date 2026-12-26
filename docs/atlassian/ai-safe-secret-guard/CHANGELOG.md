# Changelog — AI-Safe Secret & PII Guard for Jira & Confluence

## [1.0.0] - 2026-12-26

### Added
- Cross-product Jira Issue Panel, Jira Admin Audit Dashboard, Confluence Content Byline, and Confluence Global Settings built with Forge UI Kit 2 (`render: native`) on `nodejs22.x`.
- Automatic Forge triggers for Jira issue create/update/comment and Confluence page create/update events.
- Redaction-first scanner for AWS, GitHub, Stripe, Slack, JWT, PEM private keys, DB URIs, Luhn credit cards, SSN, Indian PAN, IBAN, optional high-entropy tokens, and custom regex rules.
- Rovo-Ready AI-Hygiene Score (0–100, A–F), false-positive dismissal persistence, automatic `REMEDIATED` transitions, excluded project/space settings, allowlists, and formula-safe audit CSV export.
- Runtime input sanitization hardening on `rescanEntity` ensuring browser callers cannot inject spoofed payloads.
- 100% `Runs on Atlassian` zero-external-egress manifest posture.
