# Page Expiry & Compliance Recertification Lite

**Publisher:** Geetesh Gupta · **Product:** Confluence Cloud · **Platform:** 100% Pure Atlassian Forge (`Runs on Atlassian`, zero external egress)  
**Pricing:** Free for up to 10 users · **\$1.25/user/month** (11–100 users, volume discounts above 100) · **Annual = 10× monthly** (2 months free) · 30-day free trial (Paid via Atlassian)

## Overview

Keep ISO 27001 and SOC 2 policies, SOPs, and runbooks audit-ready inside Confluence Cloud without heavyweight document-control suites — running 100% natively on Atlassian Forge.

## Key Features

- **Page Freshness Byline:** Shows color-coded `Verified`, `Due Soon` (14-day window), `Expired`, or `Untracked` status directly on every Confluence page.
- **Flexible Review Cycles & One-Click Recertification:** Assign owners and 30 / 90 / 180 / 365-day review cycles; click **Recertify Today** with an optional compliance note to append an immutable entry (reviewer, Confluence version, timestamp) capped cleanly at 50 entries per page.
- **Anti-Spam Daily Scheduled Sweep:** Automatically checks tracked pages daily, prunes deleted or archived pages from `@forge/kvs`, and posts polite reminder comments at most once every 7 days per page.
- **Space Compliance Dashboard:** Displays overall Space Freshness %, filters by `All`, `Expired`, `Due Soon`, `Current`, and `Unassigned`, and supports manual on-demand sweeps.
- **Auditor-Ready ISO 27001 / SOC 2 CSV Export:** Exports review metadata with RFC 4180 quoting and spreadsheet formula-injection neutralization.

## Permissions

- `storage:app` — page policies and bounded recertification audit logs in `@forge/kvs`
- `read:page:confluence`, `read:space:confluence`, `read:user:confluence`
- `write:comment:confluence` — used exclusively for 7-day rate-limited reminder comments during sweeps
- Zero `permissions.external` entries.

## Support & Privacy

- **Issues & Feature Requests:** [github.com/geetesh-gupta/plugins-support/issues](https://github.com/geetesh-gupta/plugins-support/issues)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
