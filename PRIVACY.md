# Privacy Policy — Zero-Telemetry & Local-First Data Residency

**Effective Date:** December 25, 2026  
**Last Updated:** December 26, 2026  
**Publisher:** Geetesh Gupta (independent individual developer)  
**Contact:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)  
**Canonical Policy URL:** `https://github.com/geetesh-gupta/plugins-support/blob/main/PRIVACY.md`

This Privacy Policy covers all plugins, apps, utilities, and modules released independently by **Geetesh Gupta** on the **JetBrains Marketplace**, the **Odoo Apps Store**, the **Framer Marketplace**, the **Freshworks Marketplace**, the **Apify Store**, the **Atlassian Marketplace**, the **Chrome Web Store & Microsoft Edge Add-ons**, the **Canva Apps Marketplace**, and the **cTrader Store**:

JetBrains Marketplace:
- **ConfigShift Pro**
- **Commit Guardrails**
- **Direnv Vault Pro**
- **SQLFluff Studio Pro**
- **JSON Browser**
- **MongoDB Browser** (listed as `Mongo DB Browser`)

Odoo Apps Store (Odoo 18.0 & 19.0):
- **RBAC Read-Only MCP Server** (`gg_rbac_mcp_server`)
- **Field-Level Security & Audit Trail Guard** (`gg_field_security_audit`)
- **Active Session & Idle Timeout Security Monitor** (`gg_session_security_guard`)

Framer Marketplace:
- **CMS Snapshot Backup & Rollback Vault** (`cms-backup-vault`)
- **Pre-Publish Agency QA Gate** (`agency-qa-gate`)
- **Lossless Bulk CMS CSV / JSON Diff & Sync** (`cms-bulk-sync`)

Freshworks Marketplace:
- **PII & Secret Shield** (`fw-pii-secret-shield`)
- **Parent-Child Ticket Dependency Guard** (`fw-parent-child-guard`)
- **Multi-Agent SLA Handover & Breach Attribution** (`fw-sla-handover-tracker`)

Apify Store (Standby MCP Actors):
- **Domain Security & Stack Posture MCP** (`domain-posture-mcp`)
- **SaaS Pricing & Changelog Diff Radar MCP** (`saas-change-radar-mcp`)
- **Marketplace & App Store Intel MCP** (`marketplace-intel-mcp`)
- **SaaS Trust Center & Subprocessor TPRM Watcher MCP** (`tprm-trust-watcher-mcp`)
- **OSS Supply-Chain & CVE Risk Auditor MCP** (`supply-chain-risk-mcp`)
- **SEC EDGAR Filings & Insider Trades MCP** (`sec-edgar-intel-mcp`)
- **AI Search, `llms.txt` & Technical SEO Auditor MCP** (`ai-search-seo-auditor-mcp`)
- **SaaS Status Page & Outage Intelligence MCP** (`saas-status-radar-mcp`)
- **OpenAPI & API Contract Drift Auditor MCP** (`openapi-drift-auditor-mcp`)
- **Domain RDAP, Registrar & Cert-Transparency Recon MCP** (`rdap-ct-recon-mcp`)
- **Sitemap, Redirect Chain & Broken-Link Auditor MCP** (`sitemap-link-auditor-mcp`)
- **FDA Recalls, Approvals & ClinicalTrials Intel MCP** (`fda-trials-intel-mcp`)
- **Wayback Machine Historical Snapshot & Diff MCP** (`web-archive-diff-mcp`)

Atlassian Marketplace (Pure Forge Cloud Apps — `Runs on Atlassian`, Zero External Egress):
- **Inline Comments Hub for Confluence** (`ari:cloud:ecosystem::app/5ac2cd29-cae7-44a5-a495-d940e0a5684e`)
- **AI-Safe Secret & PII Guard for Jira & Confluence** (`ari:cloud:ecosystem::app/4d4af5d8-7faf-468c-807b-75d322d46eff`)
- **Page Expiry & Compliance Recertification Lite** (`ari:cloud:ecosystem::app/bbc87d58-3fc0-46fc-8392-dd305ad7381a`)

Chrome Web Store & Microsoft Edge Add-ons (100% Local-First MV3 Extensions — Zero `<all_urls>`):
- **AI Chat PII & Secret Paste-Shield** (`ai-pii-paste-shield`)
- **AI Folders & Prompt Vault (Local-First)** (`ai-folders-prompt-vault`)
- **Agency QA, WCAG & SEO Pre-Launch Gate** (`agency-qa-wcag-inspector`)
- **Offline API, JSON & HAR Diff DevTools** (`offline-api-json-diff-devtools`)
- **Multi-Tenant Session & Cookie Switcher** (`multi-tenant-session-switcher`)

Canva Apps Marketplace (100% Client-Side Local Apps — Zero Developer Servers, Zero Telemetry):
- **Carousel Architect** (`AAHOGOmqhWY`)
- **Bulk QR & Catalog** (`AAHOGK79gVY`)
- **Print DPI & Bleed** (`AAHOGDa6whs`)
- **Brand WCAG Audit** (`AAHOGEDsWdY`)
- **Vector SVG FX Lab** (`AAHOGJ870Y0`)

cTrader Store (100% Offline C# Risk & Analytics Utilities — Zero Developer Servers, Zero Telemetry):
- **Prop-Firm Daily Drawdown & Max-Loss Auto-Lock Guard** (`PropDrawdownGuardRobot`)
- **Visual One-Click Position-Size & Risk-Reward Calculator Panel** (`RiskLotCalculatorRobot`)
- **Automated Execution Slippage & Trade Journal CSV/HTML Exporter** (`SlippageJournalRobot`)

---

## 1. Core Privacy Guarantees

Every published plugin covered by this policy is architected around strict minimization, zero telemetry, and local-first execution:

- **Zero Telemetry & Zero Analytics:** Plugins contain no usage analytics, tracking pixels, advertising identifiers, cookies, fingerprinting, or automated crash/error reporters.
- **Zero Developer Backend Servers:** Geetesh Gupta operates **no external backend servers, no hosted databases, and no proxy services** that receive, inspect, or store customer code, configuration files, credentials, or operational data.
- **Zero Sale or Brokerage of Data:** No personal, workspace, or behavioral data is sold, rented, traded, or shared with advertisers or data brokers.
- **Zero AI/ML Training:** Customer data is never used to train, fine-tune, or evaluate machine-learning or AI models.
- **Secret Redaction Hygiene:** Plugins designed around configuration, environment variables, or pre-commit scanning mask or redact sensitive values by default rather than writing raw secrets to logs or UI notifications.

---

## 2. Summary Data Residency Matrix

| Marketplace | Execution Environment | Data Storage Location | External Egress to Publisher | Publisher Sub-Processors |
| --- | --- | --- | :---: | :---: |
| **JetBrains Marketplace** | Local user workstation (inside JetBrains IDE) | Local filesystem & JetBrains `PasswordSafe` | **None** | None |
| **Odoo Apps Store** | Customer's own Odoo 17/18/19 instance | Customer's own PostgreSQL database | **None** | None |
| **Framer Marketplace** | Local user browser (inside Framer Editor plugin iframe) | Browser `localStorage` (license status cache only; snapshots saved locally to disk) | **None** (optional Pro license key check goes directly to Polar.sh; zero site/CMS content transmitted) | Polar.sh (Merchant of Record, license key validation only) |
| **Freshworks Marketplace** | Customer's own Freshdesk / Freshservice instance (Platform v3.0 serverless + Crayons UI) | Freshworks built-in $db & customer ticket records | **None** | None |
| **Apify Store** | Ephemeral Apify Cloud Standby containers & batch runs (caller's Apify account) | Caller's Apify run datasets & optional caller-owned Key-Value Store (`saas-change-radar-mcp` and `tprm-trust-watcher-mcp` only) | **None** | None (Apify Cloud hosts runtime execution and billing natively) |
| **Atlassian Marketplace** | Atlassian Forge Cloud (`nodejs22.x`, UI Kit 2 `render: native`, `Runs on Atlassian`) | Tenant-scoped Atlassian Forge Storage (`@forge/kvs`) only | **None** (zero `permissions.external` entries) | None (Atlassian Cloud hosts runtime, Data Residency & billing natively) |
| **Chrome Web Store & Edge Add-ons** | Local user browser (Manifest V3 — zero `<all_urls>`, zero remote code) | Browser `chrome.storage.local`, IndexedDB, & volatile tab `sessionStorage` | **None** (optional Pro license validation sends only license key to Polar.sh / Paddle; zero page/prompt/cookie data transmitted) | Polar.sh / Paddle (Merchant of Record, optional license key validation only) |
| **cTrader Store** | Local user workstation (inside cTrader Desktop / Automate) | Local cTrader `LocalStorage` (`PropDrawdownGuardRobot`) or local user-chosen export folder (`SlippageJournalRobot`); zero storage for `RiskLotCalculatorRobot` | **None** | None (cTrader Store handles licensing and billing natively) |

---

## 3. Marketplace-Specific Data Handling

### 3.1 JetBrains Marketplace (Offline IDE Plugins)

Applies to **ConfigShift Pro**, **Commit Guardrails**, **Direnv Vault Pro**, **SQLFluff Studio Pro**, **JSON Browser**, and **MongoDB Browser** (listed as `Mongo DB Browser`).

- **Local Execution:** All parsing, file conversion, pre-commit checks, secret/PII scanning, `.envrc` evaluation, SQL linting, and JSON Workbench operations execute exclusively inside your local JetBrains IDE process on your workstation (**air-gap compatible** with zero outbound network calls for ConfigShift Pro, Commit Guardrails, Direnv Vault Pro, SQLFluff Studio Pro, and JSON Browser).
- **User-Configured Database Endpoints (MongoDB Browser):** **MongoDB Browser** communicates **exclusively** with the MongoDB server endpoints you explicitly configure. It sends zero telemetry, zero analytics, and zero data to Geetesh Gupta or any third-party service.
- **Zero Cloud Egress to Publisher:** None of these plugins make outbound network calls to Geetesh Gupta or any third-party telemetry service.
- **Licensing:** Commercial/trial license validation uses JetBrains' built-in offline `LicensingFacade` inside the IDE without sending source code or file contents to the publisher.
- **Credentials:** If a plugin supports optional user-configured endpoints, credentials are stored solely in the IDE's native encrypted **JetBrains `PasswordSafe`** and never exported to plaintext files or publisher infrastructure.
- **Local Logs:** Any diagnostic messages written to `idea.log` avoid printing raw secret values.

### 3.2 Odoo Apps Store (Self-Hosted Odoo Modules)

Applies to **RBAC Read-Only MCP Server** (`gg_rbac_mcp_server`), **Field-Level Security & Audit Trail Guard** (`gg_field_security_audit`), and **Active Session & Idle Timeout Security Monitor** (`gg_session_security_guard`) for Odoo `17.0`, `18.0`, and `19.0`.

- **Self-Hosted Customer-Instance Execution:** All three modules execute **exclusively inside your own Odoo 17/18/19 instance and PostgreSQL database** (including Odoo.sh or self-hosted deployments managed by you).
- **Zero Egress to Publisher:** None of the modules make outbound network calls to Geetesh Gupta, any hosted backend, or any third-party analytics/telemetry endpoint.
- **Zero External PyPI Dependencies:** All three modules use only Python standard library code and Odoo core frameworks.
- **Privacy-Safe Storage & Logging:** Bearer tokens and session identifiers are stored strictly as SHA-256 hashes (raw secrets/cookies are never persisted); IP addresses are masked (IPv4 `/24`, IPv6 `/48`); User-Agent strings are truncated/summarized; and audit logs mask sensitive values before hashing.

### 3.3 Framer Marketplace (Browser-Local Framer Plugins)

Applies to **CMS Snapshot Backup & Rollback Vault** (`cms-backup-vault`), **Pre-Publish Agency QA Gate** (`agency-qa-gate`), and **Lossless Bulk CMS CSV / JSON Diff & Sync** (`cms-bulk-sync`).

- **100% Browser-Local Execution:** All CMS snapshotting, SHA-256 checksumming, diffing, rollback planning, canvas QA rule evaluation, WCAG 2.1 contrast math, CSV/JSON parsing, validation, slug sanitization, and HTML/CSV/JSON exports execute **100% locally inside your browser** within the Framer Editor plugin iframe.
- **Zero Site or CMS Content Upload:** Zero Framer project content, CMS items, schemas, layer names, copy, images, or exported reports are ever uploaded to Geetesh Gupta or any third-party analytics/telemetry server. Backup snapshots and reports are saved directly to your local disk.
- **Zero Publisher Backend Servers:** Plugin static bundles are served purely via static asset hosting (**Cloudflare Pages / GitHub Pages**) with zero publisher-operated backend APIs or databases.
- **Minimal License Key Validation (Polar.sh):** Free-tier features make zero outbound network requests. Only when a user explicitly enters a Pro license key does the plugin send an allowlisted JSON payload directly from the browser to Polar.sh (`POST https://api.polar.sh/v1/customer-portal/license-keys/validate`) containing **ONLY** `{ key, organization_id }` (plus optional `benefit_id` / `activation_id` when configured). No site, project, or CMS data is ever transmitted.
- **Local License Status Cache (7-Day Offline Grace):** Browser `localStorage` stores only non-sensitive license metadata (product ID, validation state, timestamp, and optional expiry / masked display key — never site data) to support a **7-day offline grace period**. Clearing the license or browser storage immediately removes this cache.

### 3.4 Freshworks Marketplace (100% Native Zero-Server Apps)

Applies to **PII & Secret Shield** (`fw-pii-secret-shield`), **Parent-Child Ticket Dependency Guard** (`fw-parent-child-guard`), and **Multi-Agent SLA Handover & Breach Attribution** (`fw-sla-handover-tracker`).

- **100% Native Platform v3.0 Execution:** All three apps run exclusively inside your own **Freshdesk** (`support_ticket`) and/or **Freshservice** (`service_ticket`) instance using Freshworks' native Platform v3.0 serverless runtime and Crayons UI v4 frontend components.
- **Zero External Developer Backend Servers & Least-Privilege Templates:** Geetesh Gupta operates **no external servers, proxies, or hosted databases** for these apps. Outbound requests are restricted strictly to your own configured Freshdesk/Freshservice domain via least-privilege `config/requests.json` templates, with zero calls to publisher infrastructure or third-party analytics/telemetry services.
- **Zero-Leak Secret & PII Redaction Hygiene:** **PII & Secret Shield** stores only anonymized ledger counters (`date`, `ticketId`, `ruleCategory`, `count`) in Freshworks `$db` — raw secrets, API keys, payment cards, SSNs, PANs, Aadhaar numbers, emails, and phone numbers are **never** written to audit notes, `$db`, CSV exports, or diagnostic logs.
- **Built-In `$db` Residency & Native Billing:** Operational app state (such as anonymized compliance counters and SLA holding segments) resides strictly inside Freshworks' built-in `$db` scoped to your instance and is deleted automatically upon app uninstall. Subscription and trial billing is handled natively through Freshworks Marketplace — Geetesh Gupta operates no external billing processor for Freshworks apps.

### 3.5 Apify Store (Standby MCP Actors)

Applies to all 13 published Standby MCP Actors: **Domain Security & Stack Posture MCP** (`domain-posture-mcp`), **SaaS Pricing & Changelog Diff Radar MCP** (`saas-change-radar-mcp`), **Marketplace & App Store Intel MCP** (`marketplace-intel-mcp`), **SaaS Trust Center & Subprocessor TPRM Watcher MCP** (`tprm-trust-watcher-mcp`), **OSS Supply-Chain & CVE Risk Auditor MCP** (`supply-chain-risk-mcp`), **SEC EDGAR Filings & Insider Trades MCP** (`sec-edgar-intel-mcp`), **AI Search, `llms.txt` & Technical SEO Auditor MCP** (`ai-search-seo-auditor-mcp`), **SaaS Status Page & Outage Intelligence MCP** (`saas-status-radar-mcp`), **OpenAPI & API Contract Drift Auditor MCP** (`openapi-drift-auditor-mcp`), **Domain RDAP, Registrar & Cert-Transparency Recon MCP** (`rdap-ct-recon-mcp`), **Sitemap, Redirect Chain & Broken-Link Auditor MCP** (`sitemap-link-auditor-mcp`), **FDA Recalls, Approvals & ClinicalTrials Intel MCP** (`fda-trials-intel-mcp`), and **Wayback Machine Historical Snapshot & Diff MCP** (`web-archive-diff-mcp`).

- **Ephemeral Apify Cloud Execution:** All 13 Actors execute inside ephemeral **Apify Cloud Standby containers** (`/mcp`) and batch runs governed exclusively by the caller's Apify account.
- **Zero Publisher Backend Servers or Telemetry:** Geetesh Gupta operates **no external backend servers, no hosted databases, no proxy services, and no third-party analytics/telemetry** for these Actors.
- **Strict SSRF Guard:** Every outbound HTTP(S), DNS, and TLS request validates initial URLs, child sitemaps, and redirect hops before opening a network connection — blocking private/reserved IPv4 and IPv6 ranges (RFC 1918, loopback, link-local, metadata endpoints), `localhost` and internal hostnames, and non-HTTP(S) schemes with structured `SSRF_BLOCKED` errors.
- **Public-Data-Only Fetching & Transparent User-Agents:** Actors fetch publicly accessible web pages, DNS/TLS/RDAP/Certificate Transparency records, open-source package registries and OSV advisories, public regulatory APIs (openFDA, ClinicalTrials.gov v2), Wayback Machine archives, and software marketplace listings only. Standard Actors identify transparently as `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`. **`sec-edgar-intel-mcp`** complies with SEC EDGAR public API fair-access rules by sending `User-Agent: GeeteshGupta ResearchBot (geeteshgupta98@gmail.com)` and enforcing `<= 8` requests/second via an internal token-bucket rate limiter.
- **Caller-Owned Optional Snapshots:** Eleven of the thirteen Actors persist no cross-run state (inline inputs such as OpenAPI specs or dependency manifests are processed strictly in memory). **`saas-change-radar-mcp`** and **`tprm-trust-watcher-mcp`** store optional normalized baselines **solely inside the caller's own Apify Key-Value Store**, or run 100% statelessly when callers pass `previousSnapshotJson` / `previousReportJson`.
- **Fair Native Pay-Per-Event Billing:** Billing is handled natively by Apify Store Pay-Per-Event (`$0` actor start, Store tier discounts enabled). Validation failures, SSRF rejections, `404`/`429` responses, malformed sitemaps/specs, and upstream `4xx`/`5xx` errors incur **zero** PPE charges.

### 3.6 Atlassian Marketplace (Pure Forge Cloud Apps — `Runs on Atlassian`)

Applies to **Inline Comments Hub for Confluence**, **AI-Safe Secret & PII Guard for Jira & Confluence**, and **Page Expiry & Compliance Recertification Lite**.

- **100% Pure Atlassian Forge (`Runs on Atlassian`):** All three apps execute strictly inside Atlassian Cloud (`nodejs22.x`, UI Kit 2 `render: native`) with **zero `permissions.external` entries** (zero external fetch, images, scripts, styles, frames, or fonts). Geetesh Gupta operates **no external backend servers, no proxy APIs, no databases, and no telemetry** for these apps.
- **Data Residency & Native Storage:** All app data (short-lived 5-minute TTL comment cache, masked finding metadata, or page review policies and the latest 50 recertification entries per page) resides exclusively inside your tenant's **Atlassian Forge Storage (`@forge/kvs`)**, inheriting Atlassian Cloud encryption and Data Residency guarantees automatically.
- **Least-Privilege Scopes & Zero-Leak Hygiene:**
  - **Inline Comments Hub for Confluence** requests strictly read-only Confluence scopes (`storage:app`, `read:page:confluence`, `read:comment:confluence`, `read:space:confluence`, `read:user:confluence`) and queries Confluence via `asUser()` so page restrictions are respected automatically.
  - **AI-Safe Secret & PII Guard** requests read-only Jira/Confluence scopes (`storage:app`, `read:jira-work`, `read:page:confluence`, `read:space:confluence`, `read:confluence-content.summary`) and follows a strict **redaction-first invariant**: raw secrets, tokens, keys, and PII are **never** written to `@forge/kvs`, logs, UI views, or CSV exports — only masked snippets and non-reversible SHA-256 fingerprints are stored.
  - **Page Expiry & Compliance Recertification Lite** requests `storage:app`, `read:page:confluence`, `read:space:confluence`, `read:user:confluence`, and `write:comment:confluence` (solely for 7-day rate-limited compliance reminder comments during the daily scheduled sweep; deleted/archived pages are pruned automatically).
- **Formula-Safe Exports & Native Billing:** All CSV exports neutralize spreadsheet formula-injection prefixes (`=`, `+`, `-`, `@`, `\t`, `\r`) with RFC 4180 quoting. Subscription billing (Paid via Atlassian) and 30-day free trials are handled natively by Atlassian Marketplace.

### 3.7 Chrome Web Store & Microsoft Edge Add-ons (100% Local-First MV3 Extensions)

Applies to **AI Chat PII & Secret Paste-Shield** (`ai-pii-paste-shield`), **AI Folders & Prompt Vault (Local-First)** (`ai-folders-prompt-vault`), **Agency QA, WCAG & SEO Pre-Launch Gate** (`agency-qa-wcag-inspector`), **Offline API, JSON & HAR Diff DevTools** (`offline-api-json-diff-devtools`), and **Multi-Tenant Session & Cookie Switcher** (`multi-tenant-session-switcher`).

- **100% Browser-Local Execution:** All secret/PII scanning, reversible placeholder unmasking, folder/prompt IndexedDB storage, WCAG/SEO DOM audits, JSON/GraphQL diffing, codegen, HAR sanitization, and AES-256-GCM cookie/storage encryption execute **exclusively inside your browser** on your workstation with zero remote executable code.
- **Zero `<all_urls>` & Least-Privilege Permissions:** None of the five extensions request `<all_urls>` or `*://*/*` at install time. Paste-Shield runs strictly on 6 named AI chat hosts; Folders & Prompt Vault runs strictly on 3 named AI chat hosts; Agency QA runs solely via `activeTab` + `scripting` on user click; Offline API Diff runs solely inside DevTools with zero host permissions; Session Switcher requests per-origin access only when you explicitly click Save or Switch for that origin.
- **Zero-Leak Secret & Encryption Hygiene:** Paste-Shield stores placeholder reversal maps exclusively in volatile tab `sessionStorage` and writes only anonymized category/count metadata (never raw secrets or PII) to local audit logs. Session Switcher derives AES-256-GCM keys via PBKDF2-SHA256 (310,000 iterations) with fresh random 16-byte salts and 12-byte IVs and never persists your passphrase.
- **Optional License Validation Only (Polar.sh / Paddle):** Free features and the 7-day local trial make zero outbound network requests. Only if you click **Activate License** does the extension send an allowlisted request directly to `api.polar.sh` (or configured Paddle endpoint) containing **only** the license key and organization/product ID, cached locally for a 7-day offline grace window. Zero prompts, DOM content, API payloads, headers, or cookies are ever transmitted.

### 3.8 cTrader Store (100% Offline cTrader Automate C# Utilities)

Applies to **Prop-Firm Daily Drawdown & Max-Loss Auto-Lock Guard** (`PropDrawdownGuardRobot`), **Visual One-Click Position-Size & Risk-Reward Calculator Panel** (`RiskLotCalculatorRobot`), and **Automated Execution Slippage & Trade Journal CSV/HTML Exporter** (`SlippageJournalRobot`).

- **100% Local Offline Execution & Zero Telemetry:** All three utilities execute strictly inside your local cTrader Desktop / Automate runtime with **zero external network calls**, **zero third-party NuGet runtime dependencies**, **zero analytics**, and **zero publisher backend servers**.
- **Least-Privilege `AccessRights`:**
  - `PropDrawdownGuardRobot` and `RiskLotCalculatorRobot` declare **`AccessRights.None`** (zero internet, zero filesystem, zero registry). `PropDrawdownGuardRobot` optionally persists its tamper-evident SHA-256 audit ledger CSV strictly inside cTrader's built-in `LocalStorage` (`LocalStorageScope.Instance`).
  - `SlippageJournalRobot` declares **`AccessRights.FullAccess`** solely because Spotware deprecated `AccessRights.FileSystem` as a compile error in `.NET 6.0+` cTrader Automate; the assembly contains zero network/internet/registry code and writes strictly to your local export folder (default: `MyDocuments\GG_SlippageJournal`) for RFC 4180 formula-safe CSV and self-contained offline HTML5 trade journals. Exported HTML dashboards include a strict `Content-Security-Policy` (`default-src 'none'; style-src 'unsafe-inline'; img-src data:;`) with zero external scripts, CDNs, or fonts.
- **Native Store Licensing & Billing:** Licensing, trials, one-time purchases, and monthly rentals are handled natively by cTrader Store — Geetesh Gupta collects no payment card details, broker credentials, or trading account data.
- **Deterministic Risk & Analytics Utility Disclaimer:** These utilities perform deterministic pure-`decimal` calculations and local record-keeping only; they do not provide financial advice, generate signals, or guarantee trading profits.
---

## 4. Voluntary Support Correspondence

The only personal data Geetesh Gupta ever directly receives is information you **voluntarily** provide when seeking support:

- **Public GitHub Issues:** Issues submitted to `https://github.com/geetesh-gupta/plugins-support/issues` are publicly visible and governed by GitHub's privacy statement. **Do NOT post real API keys, tokens, passwords, customer PII, proprietary source code, or billing details in public GitHub issues.**
- **Private Support Email:** Emails sent to [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) (including sender address, subject, message body, and any attachments you choose to include) are used solely to investigate and resolve your inquiry.

---

## 5. Sub-Processors

Geetesh Gupta operates **zero publisher-managed sub-processors** for runtime plugin data.

Data processed by a plugin or module touches only:

1. **Your local workstation and JetBrains IDE** (for JetBrains Marketplace plugins), **your own Odoo 18/19 instance and PostgreSQL database** (for Odoo Apps Store modules), **your local browser inside the Framer Editor iframe** (for Framer Marketplace plugins), **your Freshdesk / Freshservice instance and Freshworks built-in `$db`** (for Freshworks Marketplace apps), **ephemeral Apify Cloud containers, run datasets, and optional caller-owned Apify Key-Value Store** (for Apify Store Actors), or **your tenant's Atlassian Cloud Forge runtime and `@forge/kvs` storage** (for Atlassian Marketplace Forge apps), governed by your environment controls;
2. **Polar.sh / Paddle** (Merchant of Record), contacted **solely** when you voluntarily enter a Pro license key in a Framer Marketplace plugin or Chrome/Edge extension — receiving only the allowlisted license validation payload (`key`, `organization_id`, and optional `benefit_id` / `activation_id`) and **never** receiving site, project, prompt, DOM, API, cookie, or CMS content (static Framer plugin bundles are hosted on Cloudflare Pages / GitHub Pages); and
3. **GitHub / Gmail**, solely when you voluntarily open a public issue or email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for support.

---

## 6. Data Retention & Deletion

- **Plugin Runtime Data:** Controlled entirely by you on your local workstation (uninstall the plugin or delete local project files at any time), your Odoo instance, your Freshworks instance (uninstalling a Freshworks app automatically removes its built-in `$db` app data), your Atlassian Cloud site (uninstalling a Forge app removes its tenant-scoped `@forge/kvs` data per Atlassian Forge platform guarantees), or your Apify account (delete ephemeral run datasets or Key-Value Store baseline records for `saas-change-radar-mcp` and `tprm-trust-watcher-mcp` directly in the Apify Console at any time; or run them statelessly via `previousSnapshotJson` / `previousReportJson`).
- **Support Emails:** Retained only as long as reasonably necessary to resolve the inquiry and maintain support continuity, and **deleted upon request within 30 calendar days** when requested via [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com).
- **Public GitHub Issues:** May be edited or deleted directly by the author via GitHub, or redacted upon request if sensitive information is accidentally posted.

---

## 7. Security & Responsible Disclosure

To report a security vulnerability, accidental data exposure, or privacy concern:

- Email **[geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)** privately (do **not** file a public GitHub issue for unpatched security vulnerabilities).
- Include the affected plugin, version, reproduction steps, and redacted impact notes.
- **Target initial acknowledgement:** within **48 hours**.

---

## 8. Children's Privacy

These developer productivity plugins are not directed to individuals under the age of **16**, and Geetesh Gupta does not knowingly collect personal data from children under 16. If you believe a child has submitted personal data via voluntary support correspondence, contact [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for prompt deletion.

---

## 9. GDPR, CCPA/CPRA & International Privacy Rights

Because published plugins operate locally on your workstation with zero developer-side collection, Geetesh Gupta generally does **not** hold runtime personal data subject to access, rectification, portability, or erasure requests.

For any personal data provided via voluntary support correspondence (such as email), individuals in the EEA, UK, California, and other jurisdictions with applicable privacy laws may exercise rights to **access, correct, export, restrict, object to processing, or delete** their data — and will never face discrimination for doing so — by emailing [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com).

- No personal information is "sold" or "shared" for cross-context behavioral advertising as defined by the CCPA/CPRA.
- Legal basis for processing voluntary support emails under GDPR (where applicable) is **legitimate interest** in responding to your request and/or **performance of a contract** (providing product support).

---

## 10. Changes to This Policy

Updates to this Privacy Policy are tracked publicly via Git commit history in this repository (`https://github.com/geetesh-gupta/plugins-support/commits/main/PRIVACY.md`). Material changes will update the **Last Updated** date at the top of this document. Continued use of a plugin after an updated policy is published constitutes acknowledgement of the revised policy.
