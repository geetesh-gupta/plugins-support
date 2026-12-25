# Pre-Publish Agency QA Gate

![Platform](https://img.shields.io/badge/platform-Framer-0055FF)
![Pricing](https://img.shields.io/badge/pricing-Free%20%2F%20%2429%20one--time-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Deterministic pre-publish SEO, Accessibility (WCAG 2.1), Link Hygiene, and Image Performance audits directly inside your Framer project — with branded Client Handoff QA Certificate exports.

- **Plugin ID:** `agency-qa-gate`
- **Publisher:** Geetesh Gupta
- **Modes:** `canvas`
- **Free Tier:** Current page scan displaying the top 5 prioritized issues (`ERROR` before `WARN`) and readiness score
- **Pro Tier ($29 USD one-time):** Full-project audit across all pages, 1-click **Jump to Node** canvas navigation, and standalone XSS-safe HTML & formula-safe CSV Client Handoff QA Certificates

## Built-in QA Rules (`SEO-001`–`PERF-001`)

| Rule ID | Severity | Check |
| --- | --- | --- |
| `SEO-001` | `ERROR` | Missing `H1` or multiple `H1` headings on a page |
| `SEO-002` | `WARN` | Skipped heading levels (e.g., `H1` → `H3`) |
| `SEO-003` | `ERROR` / `WARN` | Missing or overlong meta title (>60 chars), meta description (>160 chars), or missing OG image |
| `A11Y-001` | `ERROR` | Non-decorative image missing alt text |
| `A11Y-002` | `ERROR` | WCAG 2.1 color contrast failure (<4.5:1 normal text, <3.0:1 large text) |
| `A11Y-003` | `WARN` | Mobile interactive button/link smaller than `44×44 px` |
| `LINK-001` | `ERROR` / `WARN` | Empty `#`/blank URL, broken internal route, or placeholder copy (`Lorem ipsum`, `TBD`, `TODO`) |
| `PERF-001` | `WARN` | Oversized raster image (`naturalWidthPx > 2500` rendered inside `< 400 px`) |

## Key Features

- Weighted site readiness score (0–100) prioritizing `ERROR` findings over `WARN` findings.
- Pure WCAG 2.1 sRGB contrast ratio calculator with normal and large-text thresholds.
- *(Pro)* 1-click **Jump to Node** selection and zoom directly on the Framer canvas.
- *(Pro)* Standalone XSS-safe HTML and formula-safe UTF-8 BOM CSV Client Handoff QA Certificate exports.
- Native Light/Dark 280px Framer sidebar UI with Polar.sh zero-backend licensing (`VALID`, `OFFLINE_GRACE`, `EXPIRED`, `FREE_PREVIEW`).

## Privacy & Zero Telemetry

All canvas scanning, contrast calculations, rule evaluation, and HTML/CSV certificate generation execute **100% locally in your browser**. No project content, layer names, copy, or images are ever uploaded to external servers. Optional Pro license validation goes directly to Polar.sh with only your license key and organization ID (7-day `localStorage` offline grace). See [PRIVACY.md](../../../PRIVACY.md#33-framer-marketplace-browser-local-framer-plugins).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **Framer Overview:** [docs/framer/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
