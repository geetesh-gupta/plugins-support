# Apify Store Standby MCP Actors

Dual-mode **Apify Standby MCP Servers** (`/mcp`) and **Batch Actors** with strict SSRF protection, fair Pay-Per-Event (PPE) billing, and zero publisher telemetry — authored and published independently by **Geetesh Gupta**.

- **Creator Profile:** [apify.com/geetesh-gupta](https://apify.com/geetesh-gupta)
- **Runtime Environment:** Ephemeral Apify Cloud Standby containers & batch runs governed by the caller's Apify account (`apify/actor-node:22`)
- **Billing Model:** Native Apify Pay-Per-Event (PPE) with **`$0` actor start** and Apify Store tier discounts enabled — validation, SSRF-blocked, and upstream error responses incur **`$0`**
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)` (and SEC-compliant `GeeteshGupta ResearchBot (geeteshgupta98@gmail.com)` for `sec-edgar-intel-mcp`)
- **Privacy & Data Residency:** Zero publisher-operated backend servers, databases, or third-party telemetry. Public-data-only fetching with strict SSRF guards. See [PRIVACY.md](../../PRIVACY.md#35-apify-store-standby-mcp-actors).
- **Support & Issues:** [Open an Issue](https://github.com/geetesh-gupta/plugins-support/issues/new/choose) or email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) for private security, privacy, or billing support.

## Actors (13 Published)

| # | Actor | Slug | Pricing (PPE) | MCP Tools | Summary | Store | Guide | Changelog |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **Domain Security & Stack Posture MCP** | `domain-posture-mcp` | `$0.005` / `domain-audit` (`$5.00 / 1,000`) | `audit_domain` | DNS/email posture (A, MX, SPF, DMARC, CAA), TLS expiry, 0–100 security header grade (`A+`–`F`), `robots.txt`/`llms.txt` AI crawl signals & tech stack fingerprint | [Store](https://apify.com/geetesh-gupta/domain-posture-mcp) | [README](./domain-posture-mcp/README.md) | [CHANGELOG](./domain-posture-mcp/CHANGELOG.md) |
| 2 | **SaaS Pricing & Changelog Diff Radar MCP** | `saas-change-radar-mcp` | `$0.010` / `page-diff` (`$10.00 / 1,000`) | `snapshot_page`, `diff_page` | Deterministic HTML normalization, multi-currency price extraction, heading-aligned semantic diffing & stateful Apify KV or stateless `previousSnapshotJson` baselines | [Store](https://apify.com/geetesh-gupta/saas-change-radar-mcp) | [README](./saas-change-radar-mcp/README.md) | [CHANGELOG](./saas-change-radar-mcp/CHANGELOG.md) |
| 3 | **Marketplace & App Store Intel MCP** | `marketplace-intel-mcp` | `$0.015` / `app-report` (`$15.00 / 1,000`) | `search_marketplace_apps`, `get_app_intel`, `find_weak_incumbents` | Normalized competitive intelligence across JetBrains, Atlassian (Forge vs Connect), Chrome Web Store & Shopify App Store with staleness and `weaknessScore` (0–100) | [Store](https://apify.com/geetesh-gupta/marketplace-intel-mcp) | [README](./marketplace-intel-mcp/README.md) | [CHANGELOG](./marketplace-intel-mcp/CHANGELOG.md) |
| 4 | **SaaS Trust Center & Subprocessor TPRM Watcher MCP** | `tprm-trust-watcher-mcp` | `$0.015` / `tprm-check` (`$15.00 / 1,000`) | `audit_vendor_trust`, `diff_subprocessors` | Vendor trust center provider & compliance cert detection, subprocessor extraction, high-risk jurisdiction flags & optional Apify KV baseline diffing | [Store](https://apify.com/geetesh-gupta/tprm-trust-watcher-mcp) | [README](./tprm-trust-watcher-mcp/README.md) | [CHANGELOG](./tprm-trust-watcher-mcp/CHANGELOG.md) |
| 5 | **OSS Supply-Chain & CVE Risk Auditor MCP** | `supply-chain-risk-mcp` | `$0.005` / `package-audit` (`$5.00 / 1,000`) | `audit_package`, `audit_manifest_dependencies` | npm, PyPI & crates.io metadata, OSV CVE advisories, typosquat checks, 0–100 risk grade (`A`–`F`) & `package.json`/`requirements.txt`/`Cargo.toml` manifest scanning | [Store](https://apify.com/geetesh-gupta/supply-chain-risk-mcp) | [README](./supply-chain-risk-mcp/README.md) | [CHANGELOG](./supply-chain-risk-mcp/CHANGELOG.md) |
| 6 | **SEC EDGAR Filings & Insider Trades MCP** | `sec-edgar-intel-mcp` | `$0.010` / `filing-lookup` (`$10.00 / 1,000`) | `lookup_company_filings`, `get_financial_facts`, `get_insider_trades` | Ticker-to-CIK resolution, SEC filings list, normalized annual US-GAAP XBRL financials with YoY growth & pure-TS Form 4 insider trade parsing (`<= 8` req/s fair access) | [Store](https://apify.com/geetesh-gupta/sec-edgar-intel-mcp) | [README](./sec-edgar-intel-mcp/README.md) | [CHANGELOG](./sec-edgar-intel-mcp/CHANGELOG.md) |
| 7 | **AI Search, `llms.txt` & Technical SEO Auditor MCP** | `ai-search-seo-auditor-mcp` | `$0.005` / `seo-audit` (`$5.00 / 1,000`) | `audit_ai_seo`, `generate_llms_txt_draft` | 16-bot `robots.txt` AI access matrix, soft-404-safe `/llms.txt` check & drafting, JSON-LD validation, technical SEO meta/headings & 0–100 readiness score | [Store](https://apify.com/geetesh-gupta/ai-search-seo-auditor-mcp) | [README](./ai-search-seo-auditor-mcp/README.md) | [CHANGELOG](./ai-search-seo-auditor-mcp/CHANGELOG.md) |
| 8 | **SaaS Status Page & Outage Intelligence MCP** | `saas-status-radar-mcp` | `$0.003` / `status-check` (`$3.00 / 1,000`) | `check_saas_status`, `check_stack_health` | Operational health & incident tracking across 40+ SaaS providers or custom status pages (Statuspage v2, Instatus, RSS/Atom) with normalized impact levels | [Store](https://apify.com/geetesh-gupta/saas-status-radar-mcp) | [README](./saas-status-radar-mcp/README.md) | [CHANGELOG](./saas-status-radar-mcp/CHANGELOG.md) |
| 9 | **OpenAPI & API Contract Drift Auditor MCP** | `openapi-drift-auditor-mcp` | `$0.010` / `api-audit` (`$10.00 / 1,000`) | `audit_openapi_spec`, `diff_openapi_specs` | OpenAPI 3.x / Swagger 2.0 JSON/YAML parsing, `$ref` resolution, 0–100 API hygiene score (`A`–`F`) & `BREAKING` vs `NON_BREAKING` contract drift diffing | [Store](https://apify.com/geetesh-gupta/openapi-drift-auditor-mcp) | [README](./openapi-drift-auditor-mcp/README.md) | [CHANGELOG](./openapi-drift-auditor-mcp/CHANGELOG.md) |
| 10 | **Domain RDAP, Registrar & Cert-Transparency Recon MCP** | `rdap-ct-recon-mcp` | `$0.008` / `rdap-recon` (`$8.00 / 1,000`) | `recon_domain_rdap`, `discover_subdomains_ct` | RFC 9083 RDAP registration/registrar/DNSSEC recon, `crt.sh` Certificate Transparency subdomain & wildcard discovery & lifecycle risk scoring | [Store](https://apify.com/geetesh-gupta/rdap-ct-recon-mcp) | [README](./rdap-ct-recon-mcp/README.md) | [CHANGELOG](./rdap-ct-recon-mcp/CHANGELOG.md) |
| 11 | **Sitemap, Redirect Chain & Broken-Link Auditor MCP** | `sitemap-link-auditor-mcp` | `$0.002` / `url-check` (`$2.00 / 1,000`) | `audit_sitemap_links`, `trace_redirect_chain` | Recursive XML sitemap parsing, manual redirect chain tracing with per-hop TTFB & SSRF checks, loop detection & broken `4xx`/`5xx` link summaries | [Store](https://apify.com/geetesh-gupta/sitemap-link-auditor-mcp) | [README](./sitemap-link-auditor-mcp/README.md) | [CHANGELOG](./sitemap-link-auditor-mcp/CHANGELOG.md) |
| 12 | **FDA Recalls, Approvals & ClinicalTrials Intel MCP** | `fda-trials-intel-mcp` | `$0.010` / `reg-query` (`$10.00 / 1,000`) | `search_fda_recalls`, `search_clinical_trials` | openFDA drug/device recalls & Drugs@FDA lookups with Class I severity flags plus ClinicalTrials.gov API v2 study search & normalization | [Store](https://apify.com/geetesh-gupta/fda-trials-intel-mcp) | [README](./fda-trials-intel-mcp/README.md) | [CHANGELOG](./fda-trials-intel-mcp/CHANGELOG.md) |
| 13 | **Wayback Machine Historical Snapshot & Diff MCP** | `web-archive-diff-mcp` | `$0.015` / `archive-diff` (`$15.00 / 1,000`) | `list_wayback_snapshots`, `diff_wayback_snapshots` | Internet Archive CDX snapshot discovery, toolbar-free (`id_`) HTML retrieval & heading-aligned historical semantic diffing | [Store](https://apify.com/geetesh-gupta/web-archive-diff-mcp) | [README](./web-archive-diff-mcp/README.md) | [CHANGELOG](./web-archive-diff-mcp/CHANGELOG.md) |

## Standby MCP Endpoints

| Actor | Standby MCP URL |
| --- | --- |
| **Domain Security & Stack Posture MCP** | `https://geetesh-gupta--domain-posture-mcp.apify.actor/mcp` |
| **SaaS Pricing & Changelog Diff Radar MCP** | `https://geetesh-gupta--saas-change-radar-mcp.apify.actor/mcp` |
| **Marketplace & App Store Intel MCP** | `https://geetesh-gupta--marketplace-intel-mcp.apify.actor/mcp` |
| **SaaS Trust Center & Subprocessor TPRM Watcher MCP** | `https://geetesh-gupta--tprm-trust-watcher-mcp.apify.actor/mcp` |
| **OSS Supply-Chain & CVE Risk Auditor MCP** | `https://geetesh-gupta--supply-chain-risk-mcp.apify.actor/mcp` |
| **SEC EDGAR Filings & Insider Trades MCP** | `https://geetesh-gupta--sec-edgar-intel-mcp.apify.actor/mcp` |
| **AI Search, `llms.txt` & Technical SEO Auditor MCP** | `https://geetesh-gupta--ai-search-seo-auditor-mcp.apify.actor/mcp` |
| **SaaS Status Page & Outage Intelligence MCP** | `https://geetesh-gupta--saas-status-radar-mcp.apify.actor/mcp` |
| **OpenAPI & API Contract Drift Auditor MCP** | `https://geetesh-gupta--openapi-drift-auditor-mcp.apify.actor/mcp` |
| **Domain RDAP, Registrar & Cert-Transparency Recon MCP** | `https://geetesh-gupta--rdap-ct-recon-mcp.apify.actor/mcp` |
| **Sitemap, Redirect Chain & Broken-Link Auditor MCP** | `https://geetesh-gupta--sitemap-link-auditor-mcp.apify.actor/mcp` |
| **FDA Recalls, Approvals & ClinicalTrials Intel MCP** | `https://geetesh-gupta--fda-trials-intel-mcp.apify.actor/mcp` |
| **Wayback Machine Historical Snapshot & Diff MCP** | `https://geetesh-gupta--web-archive-diff-mcp.apify.actor/mcp` |

## Quick MCP Client Connection

All 13 Actors work with MCP-compatible clients (Claude Desktop, Cursor, n8n, LangGraph, and custom agents) over either the **Apify MCP proxy** or the **direct Standby `/mcp` endpoint**.

### Option 1: Apify MCP Proxy

Connect via the hosted Apify MCP proxy by passing one or more Actor slugs in the `actors` query parameter:

```text
https://mcp.apify.com/?actors=geetesh-gupta/domain-posture-mcp
```

Combine multiple Actors in a single MCP session:

```text
https://mcp.apify.com/?actors=geetesh-gupta/domain-posture-mcp,geetesh-gupta/saas-change-radar-mcp,geetesh-gupta/marketplace-intel-mcp
```

### Option 2: Direct Standby `/mcp` Endpoint

Point your MCP HTTP client directly at the Actor's Standby `/mcp` URL with your Apify API token:

```json
{
  "mcpServers": {
    "domain-posture-mcp": {
      "url": "https://geetesh-gupta--domain-posture-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <APIFY_API_TOKEN>"
      }
    }
  }
}
```

> **Security Note:** Never commit or paste your real Apify API token in public repositories or GitHub issues.

## Security, SSRF Guard & Fair-Billing Guarantees

- **Strict SSRF Guard:** Every outbound fetch validates target URLs and redirects before opening a socket — blocking private/reserved IPv4 & IPv6 ranges (RFC 1918, loopback, link-local, metadata endpoints), `localhost` / internal hostnames, and non-HTTP(S) schemes with structured `SSRF_BLOCKED` errors.
- **Public-Data-Only Fetching:** Actors only inspect publicly accessible web endpoints, DNS/TLS/RDAP/CT records, open-source registries, public government/regulatory APIs, and marketplace listings. Standard Actors identify as `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`; `sec-edgar-intel-mcp` uses SEC-compliant `GeeteshGupta ResearchBot (geeteshgupta98@gmail.com)` with `<= 8` req/s rate limiting.
- **Fair Pay-Per-Event Billing:** Apify Store tier discounts are enabled and actor start cost is `$0`. Invalid inputs, SSRF rejections, HTTP `404`/`429`, and upstream `4xx`/`5xx` failures incur **zero** PPE charges.
- **Zero Publisher Telemetry:** Geetesh Gupta operates no external servers, databases, analytics, or tracking endpoints for these Actors.

## Security & Support

- **Security & Privacy Reports:** Never paste real API tokens, credentials, or sensitive internal URLs in public issues — email [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com) directly (48-hour initial acknowledgement target for security reports).
- **Privacy Policy:** [PRIVACY.md](../../PRIVACY.md#35-apify-store-standby-mcp-actors)
