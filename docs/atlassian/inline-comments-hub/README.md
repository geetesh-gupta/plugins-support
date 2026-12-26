# Inline Comments Hub for Confluence

**Publisher:** Geetesh Gupta · **Product:** Confluence Cloud · **Platform:** 100% Pure Atlassian Forge (`Runs on Atlassian`, zero external egress)  
**Pricing:** Free for up to 10 users · **\$1.00/user/month** (11–100 users, volume discounts above 100) · **Annual = 10× monthly** (2 months free) · 30-day free trial (Paid via Atlassian)

## Overview

Inline Comments Hub solves Confluence Cloud's long-standing missing inline comment dashboard (`CONFCLOUD-36602` / `CONFCLOUD-37014`) by listing every unresolved inline comment in a **Space Hub** (`confluence:spacePage`) and **Global Hub** (`confluence:globalPage`) — without sending a single byte outside Atlassian Cloud.

## Key Features

- **KPI Aging Metrics:** Track total **Open Comments**, **> 7 Days**, **> 30 Days**, and **Pages Affected** at a glance.
- **Instant Triage & Direct Jump Links:** Search highlighted text, excerpts, or page titles; filter by author and minimum age; sort by oldest, newest, or page title; click **View** to jump directly to the exact inline comment in Confluence to resolve it natively.
- **Permission-Safe Scanning (`asUser()`):** Strictly read-only Confluence API v2 queries automatically respect page restrictions (`403 Forbidden` pages are silently skipped).
- **Large-Space Resilience:** Bounded concurrency (`maxConcurrency = 5`), 18-second time-budget guard with **Load More** cursor continuation, and 5-minute TTL caching in `@forge/kvs` with one-click **Refresh Now**.
- **Formula-Safe CSV Export:** RFC 4180 CSV export with spreadsheet formula-injection neutralization (`=`, `+`, `-`, `@`, `\t`, `\r`).

## Permissions (Strictly Read-Only)

- `storage:app` — 5-minute TTL cache in tenant-scoped `@forge/kvs`
- `read:page:confluence`, `read:comment:confluence`, `read:space:confluence`, `read:user:confluence`
- Zero `write:` or `delete:` scopes; zero `permissions.external` entries.

## Support & Privacy

- **Issues & Feature Requests:** [github.com/geetesh-gupta/plugins-support/issues](https://github.com/geetesh-gupta/plugins-support/issues)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
