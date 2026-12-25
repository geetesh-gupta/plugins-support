# SEC EDGAR Filings & Insider Trades MCP

![Platform](https://img.shields.io/badge/platform-Apify%20Store-FF9013)
![Mode](https://img.shields.io/badge/mode-Standby%20MCP%20%2B%20Batch-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%240.010%20%2F%20filing--lookup-555555)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Dual-mode **Apify Standby MCP Server** (`/mcp`) and **Batch Actor** providing structured **SEC EDGAR** intelligence — ticker-to-CIK resolution, filings search, normalized annual US-GAAP XBRL financials, and pure-TypeScript Form 4 insider transaction parsing.

- **Actor Slug:** `sec-edgar-intel-mcp`
- **Apify Store:** [apify.com/geetesh-gupta/sec-edgar-intel-mcp](https://apify.com/geetesh-gupta/sec-edgar-intel-mcp)
- **Standby MCP URL:** `https://geetesh-gupta--sec-edgar-intel-mcp.apify.actor/mcp`
- **Apify MCP Proxy:** `https://mcp.apify.com/?actors=geetesh-gupta/sec-edgar-intel-mcp`
- **Publisher:** Geetesh Gupta
- **Pricing (PPE):** `$0.010` per `filing-lookup` (`$10.00 / 1,000`, Store tier discounts enabled, `$0` actor start)
- **SEC Fair-Access User-Agent:** `GeeteshGupta ResearchBot (geeteshgupta98@gmail.com)`

## Pricing (Pay-Per-Event)

| Event | Price | When charged |
| --- | --- | --- |
| `filing-lookup` | **$0.010** / lookup (`$10.00 / 1,000`) | Once per successful filings, financials, or insider-trades lookup |

Unknown tickers, invalid inputs, and upstream failures incur **$0**.

## MCP Tools (`/mcp`)

- **`lookup_company_filings`**: Resolves US stock tickers to 10-digit zero-padded CIKs using SEC's official `company_tickers.json` and lists recent filings with form type filtering (`10-K`, `10-Q`, `8-K`, `4`, etc.), inclusive date ranges (`startDate` / `endDate`), and direct EDGAR URLs.
- **`get_financial_facts`**: Normalizes annual (`10-K` / `FY`) US-GAAP XBRL metrics (`Revenues` with `RevenueFromContractWithCustomerExcludingAssessedTax` fallback, `NetIncomeLoss`, `Assets`, `CashAndCashEquivalentsAtCarryingValue`) with exact YoY growth percentages.
- **`get_insider_trades`**: Pure-TypeScript Form 4 XML parser extracting reporting owner, role, transaction date, code (`P`/`S`/`A`/`M`/`G`), shares, price per share, and `totalValueUsd` with warnings on malformed/partial XML.

## SEC Fair-Access Compliance & Privacy

- Sends SEC-compliant `User-Agent: GeeteshGupta ResearchBot (geeteshgupta98@gmail.com)` on every outbound request to `sec.gov` / `data.sec.gov`.
- Built-in `TokenBucketRateLimiter` enforces `<= 8` requests/second per SEC EDGAR fair-access guidelines.
- Fetches public regulatory filings only inside ephemeral Apify Cloud containers with zero publisher backend servers or third-party telemetry. See [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors).

## Links

- **Apify Store:** [geetesh-gupta/sec-edgar-intel-mcp](https://apify.com/geetesh-gupta/sec-edgar-intel-mcp)
- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md#35-apify-store-standby-mcp-actors)
- **Apify Overview:** [docs/apify/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
