# FDA Recalls, Approvals & ClinicalTrials Intel MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.010%20%2F%20reg--query-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** querying public **openFDA** recall/approval datasets and **ClinicalTrials.gov API v2** studies.

- **Actor Slug:** `fda-trials-intel-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/fda-trials-intel-mcp](https://apify.com/geetesh-gupta/fda-trials-intel-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--fda-trials-intel-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/fda-trials-intel-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.010` per `reg-query` (`$10.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **HTTP User-Agent:** `GGToolsBot/1.0 (+https://github.com/geetesh-gupta/plugins-support)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `reg-query` | **$0.010** / query (`$10.00 / 1,000`) | Once per successful openFDA recall search or ClinicalTrials.gov v2 study search |

Validation errors and upstream HTTP `5xx` errors incur **$0**. openFDA HTTP `404` (`NOT_FOUND`) is returned cleanly as an empty list `[]`.

## Data Sources & MCP Tools (`/mcp`)

- **Data Sources:** openFDA Drug Enforcement Recalls (`api.fda.gov/drug/enforcement.json`), Device Recalls (`api.fda.gov/device/recall.json`), Drugs@FDA approvals helper (`api.fda.gov/drug/drugsfda.json`), and ClinicalTrials.gov API v2 (`clinicaltrials.gov/api/v2/studies`).
- **`search_fda_recalls`**: Searches FDA drug or device recalls with sanitized Lucene queries (`limit <= 100`), optional `classification` filter (`Class I`, `Class II`, `Class III`), `highSeverity` boolean flag, and `classICount`.
- **`search_clinical_trials`**: Searches ClinicalTrials.gov API v2 studies with optional `status`, `phase`, and `sponsor` filters, returning normalized `ClinicalTrialSummary` records.

## Security & Privacy

Queries only public US government regulatory APIs with Lucene query sanitization inside ephemeral Apify Cloud containers — zero publisher backend servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/fda-trials-intel-mcp](https://apify.com/geetesh-gupta/fda-trials-intel-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
