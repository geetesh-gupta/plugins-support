# Geetesh Gupta — Plugins Support Hub

![Zero Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)
![Source Code](https://img.shields.io/badge/repo-docs%20%26%20support%20only-1F6FEB)
![Marketplace](https://img.shields.io/badge/marketplace-JetBrains-6B57FF)
![Odoo Apps Store](https://img.shields.io/badge/marketplace-Odoo%20Apps%20Store-714B67)
![Framer Marketplace](https://img.shields.io/badge/marketplace-Framer-0055FF)
![Freshworks Marketplace](https://img.shields.io/badge/marketplace-Freshworks-25C16F)
![Apify Store](https://img.shields.io/badge/marketplace-Apify%20Store-FF9013)
![Atlassian Marketplace](https://img.shields.io/badge/marketplace-Atlassian%20Forge-0052CC)
![cTrader Store](https://img.shields.io/badge/marketplace-cTrader%20Store-009345)
![Published Plugins](https://img.shields.io/badge/live%20plugins-6-0E8A16)

Welcome to the unified public **documentation, privacy policy, changelog, and issue tracking hub** for published software plugins by **Geetesh Gupta**.

> **Repository Scope:** This repository contains documentation, privacy policy, changelogs, and issue tracking only — **zero plugin source code.**

## Quick Navigation

- **Privacy Policy:** [PRIVACY.md](./PRIVACY.md) — official Zero-Telemetry & Local-First Data Residency policy
- **Bug Reports & Feature Requests:** [Open an Issue](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Security, Privacy & Billing Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)

---

## JetBrains Marketplace

Vendor Profile: [plugins.jetbrains.com/vendor/geetesh-gupta-org](https://plugins.jetbrains.com/vendor/geetesh-gupta-org) · Marketplace Guide: [docs/jetbrains/README.md](./docs/jetbrains/README.md)

All published JetBrains plugins contain **zero telemetry and zero analytics** and make **zero calls to publisher servers**. Five plugins run 100% offline/air-gapped; **MongoDB Browser** connects exclusively to MongoDB endpoints configured by the user.

| Product | Status | Pricing | Summary | Store | Docs | Changelog |
| --- | --- | --- | --- | --- | --- | --- |
| **ConfigShift Pro** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Freemium | Lossless `.properties` / `.yaml` / `.toml` / `.env` converter preserving comments & key order | [Listing](https://plugins.jetbrains.com/plugin/37746-configshift-pro) | [Guide](./docs/jetbrains/configshift-pro/README.md) | [Changelog](./docs/jetbrains/configshift-pro/CHANGELOG.md) |
| **Commit Guardrails** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Freemium | Offline pre-commit `NOCOMMIT`/`TEMP` alerts, secret/PII leak blocking & on-save placeholders | [Listing](https://plugins.jetbrains.com/plugin/37747-commit-guardrails) | [Guide](./docs/jetbrains/commit-guardrails/README.md) | [Changelog](./docs/jetbrains/commit-guardrails/CHANGELOG.md) |
| **Direnv Vault Pro** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Paid (14d trial) | Zero-leak `.envrc` loader with SHA-256 trust ledger, redacted logs & Visual Env Diff Inspector | [Listing](https://plugins.jetbrains.com/plugin/37748-direnv-vault-pro) | [Guide](./docs/jetbrains/direnv-vault-pro/README.md) | [Changelog](./docs/jetbrains/direnv-vault-pro/CHANGELOG.md) |
| **SQLFluff Studio Pro** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Freemium | Zero-`.tmp` in-memory stdin SQLFluff linter & auto-fixer with auto venv/dbt discovery | [Listing](https://plugins.jetbrains.com/plugin/37749-sqlfluff-studio-pro) | [Guide](./docs/jetbrains/sqlfluff-studio-pro/README.md) | [Changelog](./docs/jetbrains/sqlfluff-studio-pro/CHANGELOG.md) |
| **JSON Browser** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Paid / Pro Workbench | 100% air-gapped Excel-grade JSON Workbench (Table View 3.0, PII redactor, Semantic Diff, JSONPath/JMESPath, converters, JWT, codegen, schema & profiler) | [Listing](https://plugins.jetbrains.com/plugin/20013-json-browser) | [Guide](./docs/jetbrains/json-browser/README.md) | [Changelog](./docs/jetbrains/json-browser/CHANGELOG.md) |
| **MongoDB Browser** | ![Live](https://img.shields.io/badge/status-live-0E8A16) | Free | Browse & edit MongoDB collections with console runner, pagination, SQL queries & import/export (listed as `Mongo DB Browser`) | [Listing](https://plugins.jetbrains.com/plugin/20002-mongo-db-browser) | [Guide](./docs/jetbrains/mongodb-browser/README.md) | [Changelog](./docs/jetbrains/mongodb-browser/CHANGELOG.md) |

---

## Odoo Apps Store

Odoo 17.0, 18.0 & 19.0 Guide: [docs/odoo/README.md](./docs/odoo/README.md)

All Odoo modules are licensed under `OPL-1`, have **zero external PyPI dependencies**, contain **zero telemetry and zero analytics**, and run exclusively inside your own Odoo 17/18/19 instance and PostgreSQL database with **zero calls to publisher servers**.

| Module | Compatibility | Pricing | License | Summary | Docs | Changelog |
| --- | --- | --- | --- | --- | --- | --- |
| **RBAC Read-Only MCP Server** | Odoo 17.0 / 18.0 / 19.0 | EUR 149 (~$160) | `OPL-1` | Strictly read-only JSON-RPC 2.0 MCP endpoint (`POST /gg_mcp/v1`) with Bearer token hashing, rate limiting, field allowlists, PII masking & append-only audit logs | [Guide](./docs/odoo/rbac-mcp-server/README.md) | [Changelog](./docs/odoo/rbac-mcp-server/CHANGELOG.md) |
| **Field-Level Security & Audit Trail Guard** | Odoo 17.0 / 18.0 / 19.0 | EUR 99 (~$108) | `OPL-1` | Group-based `HIDDEN` / `READONLY` / `MASKED` / `FULL` field policies, view patching, RPC write guards, hash-chained audit diffs & formula-safe CSV export | [Guide](./docs/odoo/field-security-audit/README.md) | [Changelog](./docs/odoo/field-security-audit/CHANGELOG.md) |
| **Active Session & Idle Timeout Security Monitor** | Odoo 17.0 / 18.0 / 19.0 | EUR 79 (~$86) | `OPL-1` | Per-group idle/absolute session timeouts, concurrent session caps, privacy-safe hashed session registry, masked IPs & 1-click Force Logout | [Guide](./docs/odoo/session-security-guard/README.md) | [Changelog](./docs/odoo/session-security-guard/CHANGELOG.md) |

---

## Framer Marketplace

Framer Plugins Guide: [docs/framer/README.md](./docs/framer/README.md)

All Framer Marketplace plugins execute **100% locally inside your browser** within the Framer Editor plugin iframe with **zero telemetry, zero analytics, and zero site/CMS content uploads**. Optional Pro license validation goes directly to Polar.sh (sending only your license key and organization ID with a 7-day offline grace cache in browser `localStorage`).

| Plugin | Plugin ID | Pricing | Summary | Docs | Changelog |
| --- | --- | --- | --- | --- | --- |
| **CMS Snapshot Backup & Rollback Vault** | `cms-backup-vault` | Free / $29 one-time or $9/mo | Tamper-evident `.framer-vault.json` snapshots with SHA-256 verification, schema drift warnings, diff preview & 1-click selective rollback | [Guide](./docs/framer/cms-backup-vault/README.md) | [Changelog](./docs/framer/cms-backup-vault/CHANGELOG.md) |
| **Pre-Publish Agency QA Gate** | `agency-qa-gate` | Free / $29 one-time | Deterministic pre-publish audits across 8 rule families (`SEO-001`–`PERF-001`), WCAG 2.1 contrast math, 1-click Jump to Node & XSS-safe HTML/CSV QA Certificates | [Guide](./docs/framer/agency-qa-gate/README.md) | [Changelog](./docs/framer/agency-qa-gate/CHANGELOG.md) |
| **Lossless Bulk CMS CSV / JSON Diff & Sync** | `cms-bulk-sync` | Free / $19 one-time or $9/mo | Lossless RFC 4180 CSV & UTF-8 JSON export, strict type validation, conflict modes, partial-column update safety, saved presets & slug auto-sanitization | [Guide](./docs/framer/cms-bulk-sync/README.md) | [Changelog](./docs/framer/cms-bulk-sync/CHANGELOG.md) |

---

## Freshworks Marketplace

Freshworks Platform v3.0 Guide: [docs/freshworks/README.md](./docs/freshworks/README.md)

All Freshworks Marketplace apps are **100% native Platform v3.0 apps** executing exclusively inside your own **Freshdesk / Freshservice** instance (serverless runtime + Crayons UI v4) with **zero external developer backend servers, zero telemetry, and zero outbound calls outside your configured Freshworks domain**. Billing is handled natively by Freshworks Marketplace.

| App | Products | Pricing | Summary | Docs | Changelog |
| --- | --- | --- | --- | --- | --- |
| **PII & Secret Shield** | Freshdesk + Freshservice | $2/agent/mo (14d trial) or $29/account | Automated `AUTO_REDACT` / `ALERT_ONLY` scanning for API keys, credentials, cards (Luhn), SSN, PAN, Aadhaar (Verhoeff), emails, phones & custom regex with Zero-Leak audit ledger and formula-safe CSV export | [Guide](./docs/freshworks/pii-secret-shield/README.md) | [Changelog](./docs/freshworks/pii-secret-shield/CHANGELOG.md) |
| **Parent-Child Ticket Dependency Guard** | Freshservice | $2/agent/mo (14d trial) or $29/account | Real-time closure blocking on parents with open children, exempt ticket types, admin role override, Crayons progress widget, 1-click open-child nudge, paginated fetching (>30) & optional auto-advance | [Guide](./docs/freshworks/parent-child-guard/README.md) | [Changelog](./docs/freshworks/parent-child-guard/CHANGELOG.md) |
| **Multi-Agent SLA Handover & Breach Attribution** | Freshdesk + Freshservice | $3/agent/mo (14d trial) or $39/account | Business-hours & holiday-aware holding time per group/agent, paused status clock suspension, ping-pong bounce detection, primary breach contributor attribution & formula-safe CSV analytics | [Guide](./docs/freshworks/sla-handover-tracker/README.md) | [Changelog](./docs/freshworks/sla-handover-tracker/CHANGELOG.md) |

---

## Apify Store

Creator Profile: [apify.com/geetesh-gupta](https://apify.com/geetesh-gupta) · Apify Guide: [docs/apify/README.md](./docs/apify/README.md)

All 13 Apify Store Actors are dual-mode **Standby MCP Servers (`/mcp`) and Batch Actors** running on **Pay-Per-Event (PPE)** billing (`$0` actor start, Store tier discounts enabled, zero charges on validation/SSRF/upstream errors). Every outbound fetch enforces strict **SSRF protection**, identifies transparently (`GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)` or SEC-compliant `GeeteshGupta ResearchBot (geeteshgupta98@gmail.com)` for `sec-edgar-intel-mcp`), and operates with **zero publisher servers and zero third-party telemetry**.

| Actor | Pricing (PPE) | MCP Tools | Summary | Store | Docs | Changelog |
| --- | --- | --- | --- | --- | --- | --- |
| **Domain Security & Stack Posture MCP** | `$0.005` / `domain-audit` (`$5.00 / 1,000`) | `audit_domain` | DNS/email posture (SPF, DMARC, CAA, MX), TLS expiry, 0–100 security header grade (`A+`–`F`), `robots.txt`/`llms.txt` AI crawl signals & tech stack fingerprint | [Listing](https://apify.com/geetesh-gupta/domain-posture-mcp) | [Guide](./docs/apify/domain-posture-mcp/README.md) | [Changelog](./docs/apify/domain-posture-mcp/CHANGELOG.md) |
| **SaaS Pricing & Changelog Diff Radar MCP** | `$0.010` / `page-diff` (`$10.00 / 1,000`) | `snapshot_page`, `diff_page` | Deterministic HTML normalization, multi-currency price extraction, heading-aligned semantic diffing & stateful Apify KV or stateless `previousSnapshotJson` baselines | [Listing](https://apify.com/geetesh-gupta/saas-change-radar-mcp) | [Guide](./docs/apify/saas-change-radar-mcp/README.md) | [Changelog](./docs/apify/saas-change-radar-mcp/CHANGELOG.md) |
| **Marketplace & App Store Intel MCP** | `$0.015` / `app-report` (`$15.00 / 1,000`) | `search_marketplace_apps`, `get_app_intel`, `find_weak_incumbents` | Normalized competitive intelligence across JetBrains, Atlassian (Forge vs Connect), Chrome Web Store & Shopify App Store with staleness & `weaknessScore` (0–100) | [Listing](https://apify.com/geetesh-gupta/marketplace-intel-mcp) | [Guide](./docs/apify/marketplace-intel-mcp/README.md) | [Changelog](./docs/apify/marketplace-intel-mcp/CHANGELOG.md) |
| **SaaS Trust Center & Subprocessor TPRM Watcher MCP** | `$0.015` / `tprm-check` (`$15.00 / 1,000`) | `audit_vendor_trust`, `diff_subprocessors` | Vendor trust center & compliance cert detection, subprocessor extraction, high-risk jurisdiction alerts & optional Apify KV baseline diffing | [Listing](https://apify.com/geetesh-gupta/tprm-trust-watcher-mcp) | [Guide](./docs/apify/tprm-trust-watcher-mcp/README.md) | [Changelog](./docs/apify/tprm-trust-watcher-mcp/CHANGELOG.md) |
| **OSS Supply-Chain & CVE Risk Auditor MCP** | `$0.005` / `package-audit` (`$5.00 / 1,000`) | `audit_package`, `audit_manifest_dependencies` | npm, PyPI & crates.io metadata, OSV CVE advisories, typosquat checks, 0–100 risk grade (`A`–`F`) & manifest scanning (`package.json`, `requirements.txt`, `Cargo.toml`) | [Listing](https://apify.com/geetesh-gupta/supply-chain-risk-mcp) | [Guide](./docs/apify/supply-chain-risk-mcp/README.md) | [Changelog](./docs/apify/supply-chain-risk-mcp/CHANGELOG.md) |
| **SEC EDGAR Filings & Insider Trades MCP** | `$0.010` / `filing-lookup` (`$10.00 / 1,000`) | `lookup_company_filings`, `get_financial_facts`, `get_insider_trades` | Ticker-to-CIK resolution, SEC filings, normalized US-GAAP XBRL financials with YoY growth & Form 4 insider trade parsing (`<= 8` req/s fair access) | [Listing](https://apify.com/geetesh-gupta/sec-edgar-intel-mcp) | [Guide](./docs/apify/sec-edgar-intel-mcp/README.md) | [Changelog](./docs/apify/sec-edgar-intel-mcp/CHANGELOG.md) |
| **AI Search, `llms.txt` & Technical SEO Auditor MCP** | `$0.005` / `seo-audit` (`$5.00 / 1,000`) | `audit_ai_seo`, `generate_llms_txt_draft` | 16-bot `robots.txt` AI access matrix, soft-404-safe `/llms.txt` auditing & drafting, JSON-LD validation, meta/headings & 0–100 readiness score | [Listing](https://apify.com/geetesh-gupta/ai-search-seo-auditor-mcp) | [Guide](./docs/apify/ai-search-seo-auditor-mcp/README.md) | [Changelog](./docs/apify/ai-search-seo-auditor-mcp/CHANGELOG.md) |
| **SaaS Status Page & Outage Intelligence MCP** | `$0.003` / `status-check` (`$3.00 / 1,000`) | `check_saas_status`, `check_stack_health` | Operational health & active incidents across 40+ curated SaaS providers or custom status pages (Statuspage v2, Instatus, RSS/Atom) | [Listing](https://apify.com/geetesh-gupta/saas-status-radar-mcp) | [Guide](./docs/apify/saas-status-radar-mcp/README.md) | [Changelog](./docs/apify/saas-status-radar-mcp/CHANGELOG.md) |
| **OpenAPI & API Contract Drift Auditor MCP** | `$0.010` / `api-audit` (`$10.00 / 1,000`) | `audit_openapi_spec`, `diff_openapi_specs` | OpenAPI 3.x / Swagger 2.0 JSON/YAML parsing, `$ref` resolution, 0–100 hygiene score (`A`–`F`) & `BREAKING` vs `NON_BREAKING` contract drift diffing | [Listing](https://apify.com/geetesh-gupta/openapi-drift-auditor-mcp) | [Guide](./docs/apify/openapi-drift-auditor-mcp/README.md) | [Changelog](./docs/apify/openapi-drift-auditor-mcp/CHANGELOG.md) |
| **Domain RDAP, Registrar & Cert-Transparency Recon MCP** | `$0.008` / `rdap-recon` (`$8.00 / 1,000`) | `recon_domain_rdap`, `discover_subdomains_ct` | RFC 9083 RDAP registration/registrar/DNSSEC recon, `crt.sh` Certificate Transparency subdomain & wildcard discovery & lifecycle risk scoring | [Listing](https://apify.com/geetesh-gupta/rdap-ct-recon-mcp) | [Guide](./docs/apify/rdap-ct-recon-mcp/README.md) | [Changelog](./docs/apify/rdap-ct-recon-mcp/CHANGELOG.md) |
| **Sitemap, Redirect Chain & Broken-Link Auditor MCP** | `$0.002` / `url-check` (`$2.00 / 1,000`) | `audit_sitemap_links`, `trace_redirect_chain` | Recursive XML sitemap parsing, manual redirect chain tracing with per-hop TTFB & SSRF checks, loop detection & broken `4xx`/`5xx` link summaries | [Listing](https://apify.com/geetesh-gupta/sitemap-link-auditor-mcp) | [Guide](./docs/apify/sitemap-link-auditor-mcp/README.md) | [Changelog](./docs/apify/sitemap-link-auditor-mcp/CHANGELOG.md) |
| **FDA Recalls, Approvals & ClinicalTrials Intel MCP** | `$0.010` / `reg-query` (`$10.00 / 1,000`) | `search_fda_recalls`, `search_clinical_trials` | openFDA drug/device recalls & Drugs@FDA lookups with Class I severity flags plus ClinicalTrials.gov API v2 study search & normalization | [Listing](https://apify.com/geetesh-gupta/fda-trials-intel-mcp) | [Guide](./docs/apify/fda-trials-intel-mcp/README.md) | [Changelog](./docs/apify/fda-trials-intel-mcp/CHANGELOG.md) |
| **Wayback Machine Historical Snapshot & Diff MCP** | `$0.015` / `archive-diff` (`$15.00 / 1,000`) | `list_wayback_snapshots`, `diff_wayback_snapshots` | Internet Archive CDX snapshot discovery, toolbar-free (`id_`) HTML retrieval & heading-aligned historical semantic diffing | [Listing](https://apify.com/geetesh-gupta/web-archive-diff-mcp) | [Guide](./docs/apify/web-archive-diff-mcp/README.md) | [Changelog](./docs/apify/web-archive-diff-mcp/CHANGELOG.md) |

---

## Atlassian Marketplace (Pure Forge Cloud Apps)

Atlassian Forge Guide: [docs/atlassian/README.md](./docs/atlassian/README.md)

All three Atlassian Cloud apps are **100% Pure Atlassian Forge (`Runs on Atlassian`)** running on `nodejs22.x` with UI Kit 2 (`render: native`), **zero `permissions.external` egress**, zero publisher backend servers, zero telemetry, and native Paid via Atlassian billing (free for up to 10 users, 30-day free trial, annual = 10× monthly).

| App | Products | Pricing (11–100 users) | Scopes Posture | Summary | Docs | Changelog |
| --- | --- | --- | --- | --- | --- | --- |
| **Inline Comments Hub for Confluence** | Confluence Cloud | Free ≤10 users · **$1.00/user/mo** (annual $10/user/yr; volume discount >100) | Strictly read-only (`asUser()`) | Space & Global hubs to search, filter, age-sort, jump directly to, and export unresolved inline comments (`CONFCLOUD-36602`) with 5m cache & formula-safe CSV | [Guide](./docs/atlassian/inline-comments-hub/README.md) | [Changelog](./docs/atlassian/inline-comments-hub/CHANGELOG.md) |
| **AI-Safe Secret & PII Guard for Jira & Confluence** | Jira Cloud + Confluence Cloud | Free ≤10 users · **$1.50/user/mo** (annual $15/user/yr; security/compliance) | Strictly read-only | Real-time Rovo-Ready AI-Hygiene Score (0–100, A–F) detecting AWS/GitHub/Stripe/Slack tokens, JWTs, PEM keys, DB URIs, cards (Luhn), SSN, PAN & IBAN with redaction-first storage | [Guide](./docs/atlassian/ai-safe-secret-guard/README.md) | [Changelog](./docs/atlassian/ai-safe-secret-guard/CHANGELOG.md) |
| **Page Expiry & Compliance Recertification Lite** | Confluence Cloud | Free ≤10 users · **$1.25/user/mo** (annual $12.50/user/yr; volume discount >100) | Read + reminder comment | ISO 27001 / SOC 2 review cycles (30/90/180/365d), 1-click recertification log (cap 50), 7-day anti-spam daily sweep & formula-safe CSV exports | [Guide](./docs/atlassian/page-expiry-lite/README.md) | [Changelog](./docs/atlassian/page-expiry-lite/CHANGELOG.md) |

---

## Chrome Web Store & Microsoft Edge Add-ons (MV3 Extensions)

All five browser extensions are **100% local-first Manifest V3 extensions** containing **zero telemetry, zero analytics, zero remote executable code, and zero `<all_urls>` host permissions**. Optional Pro license validation goes directly to Polar.sh / Paddle sending **only** your user-entered license key with a 7-day offline grace cache.

| Extension | Pricing | Permissions Posture | Summary |
| --- | --- | --- | --- |
| **AI Chat PII & Secret Paste-Shield** | Free (20 scans/day) · Pro `$7/mo` or `$49/yr` · Team (5 seats) `$29/mo` | `storage` + 6 AI hosts only | Local paste/submit DLP interception for AWS/GCP/GitHub/OpenAI/Stripe/Slack keys, JWTs, PEMs, Luhn cards, SSN, PAN, Verhoeff Aadhaar, emails & custom regex with reversible tab-only unmask |
| **AI Folders & Prompt Vault (Local-First)** | Free (3 folders, 10 prompts) · Pro `$6/mo` or `$45/yr` | `storage` + 3 AI hosts only | Unified IndexedDB vault across ChatGPT, Claude & Gemini with nested folders, pins, `/slash` `{{variable}}` prompts, local search & Markdown/JSON/PDF export |
| **Agency QA, WCAG & SEO Pre-Launch Gate** | Free (5 audits/day) · Pro `$9/mo` or `$69/yr` · Agency `$29/mo` | `activeTab`, `scripting`, `storage` (0 host perms) | Deterministic WCAG 2.1 contrast math, heading hierarchy, alt/oversized images, SEO/OG cards, viewport presets & XSS-safe standalone HTML/JSON QA certificates |
| **Offline API, JSON & HAR Diff DevTools** | Free (basic viewer) · Pro `$7/mo` or `$29 lifetime` | `storage` + `devtools_page` (0 host perms) | In-memory DevTools XHR/Fetch/GraphQL inspector, structural JSON diff, TypeScript & JSON Schema codegen, safe jq-like filter & PII/auth-header-sanitized HAR export |
| **Multi-Tenant Session & Cookie Switcher** | Free (2 profiles/domain) · Pro `$8/mo` or `$59/yr` | `activeTab`, `cookies`, `scripting`, `storage` (per-origin optional) | Web Crypto PBKDF2 (310k) + AES-256-GCM encrypted per-domain cookie & storage profile switching with color badges and zero cloud sync |

---

## cTrader Store (Offline C# Risk & Journal Utilities)

All three cTrader Automate utilities are **100% offline, zero-telemetry deterministic risk-management, position-sizing, and execution-analytics tools** built with pure 128-bit C# `decimal` arithmetic (zero `double`/`float` rounding drift, zero external NuGet runtime dependencies). Deterministic utilities only — not financial advice and never "profit bots."

| Utility | Pricing | AccessRights | Summary |
| --- | --- | :---: | --- |
| **Prop-Firm Daily Drawdown & Max-Loss Auto-Lock Guard** | `$59` one-time or `$15/mo` rental | `AccessRights.None` | Balance-based (FTMO) & trailing equity HWM (FundedNext) drawdown guard with soft warnings, auto-close/cancel/lock enforcement, weekend-safe rollover, chart HUD & SHA-256 hash-chained CSV audit ledger in `LocalStorage` |
| **Visual One-Click Position-Size & Risk-Reward Calculator Panel** | `$39` one-time or `$9/mo` rental | `AccessRights.None` | Draggable SL/TP chart lines with strict volume-step floor rounding across FX (`EURUSD`, `USDJPY`), Gold (`XAUUSD`) & Indices (`US30`, `NAS100`), spread/commission deduction, min-lot floor & margin guards, partial TP planner & guarded 1-click Buy/Sell |
| **Automated Execution Slippage & Trade Journal CSV/HTML Exporter** | `$49` one-time or `$12/mo` rental | `AccessRights.None` | Favorable (`+`) vs. adverse (`-`) slippage tracking in pips & cash, Win Rate, Profit Factor, Expectancy (`$`/`R`), Sharpe-like consistency (`DecimalSqrt`), UTC session & symbol breakdowns, formula-safe RFC 4180 CSV & CSP-hardened offline HTML5 dashboards via native `SaveFileDialog` & `LocalStorage` |
---

## Support & Security Contact

- **Public Bug Reports & Feature Requests:** Use the structured templates at [github.com/geetesh-gupta/plugins-support/issues/new/choose](https://github.com/geetesh-gupta/plugins-support/issues/new/choose).
- **Private Security, Privacy, or Billing Inquiries:** Email **[geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)** (48-hour initial acknowledgement target for security reports).

> **Security Warning:** **NEVER paste real API keys, customer PII, passwords, or billing details in public GitHub issues** — email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for private support.

## Publisher

Published independently by **Geetesh Gupta** ([github.com/geetesh-gupta](https://github.com/geetesh-gupta)). All plugins adhere to the zero-telemetry, local-first privacy guarantees documented in [PRIVACY.md](./PRIVACY.md).
