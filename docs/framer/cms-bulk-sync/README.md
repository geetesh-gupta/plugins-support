# Lossless Bulk CMS CSV / JSON Diff & Sync

![Platform](https://img.shields.io/badge/platform-Framer-0055FF)
![Pricing](https://img.shields.io/badge/pricing-Free%20%2F%20%2419%20one--time%20or%20%249%2Fmo-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Safely export, validate, diff, and bulk-sync Framer CMS collections via RFC 4180 CSV and UTF-8 JSON with partial-column update safety and zero backend servers.

- **Plugin ID:** `cms-bulk-sync`
- **Publisher:** Geetesh Gupta
- **Modes:** `canvas`, `configureManagedCollection`
- **Free Tier:** Lossless CSV/JSON export, full dry-run diff preview, and bulk sync up to **20 rows** per run
- **Pro Tier ($19 USD one-time or $9/mo):** Unlimited bulk sync rows, saved column mapping presets, slug auto-sanitization, and partial-column update safety

## Key Features

- Lossless RFC 4180 CSV (with UTF-8 BOM for Excel compatibility and formula-injection neutralization) and UTF-8 JSON exports preserving exact CMS field order.
- Automatic exact and normalized column mapping (`"Published Date"` → `publishedDate`, `"Post Title"` → `postTitle`) with *(Pro)* saved column mapping presets.
- Strict client-side type coercion and validation for `string`, `number`, `boolean`, `date` (ISO & US formats), `enum`, `link`, `image`, and `formattedText` with exact row number and column error reporting (`javascript:` URLs rejected).
- Deterministic diff & sync planning across `UPSERT`, `CREATE_ONLY`, and `UPDATE_ONLY` conflict modes with full dry-run preview before writing.
- Partial-column update safety so untouched CMS fields not included in the imported file are preserved intact.
- *(Pro)* URL-safe slug auto-sanitization and deterministic collision resolution (`-2`, `-3`, ...).
- Batched CMS writes with accurate `createdCount`, `updatedCount`, `skippedCount`, and `errors` reporting.

## Usage

1. Open **Lossless Bulk CMS CSV / JSON Diff & Sync** inside your Framer project or Managed Collection view.
2. Export your collection as CSV or JSON, edit rows locally, and re-import the file.
3. Map columns (or load a saved Pro preset), choose a conflict mode (`UPSERT`, `CREATE_ONLY`, or `UPDATE_ONLY`), and inspect the dry-run diff preview.
4. Click **Apply Sync** to write validated changes in batches (up to 20 rows on Free; unlimited on Pro).

## Privacy & Zero Telemetry

All CSV/JSON parsing, type coercion, diffing, validation, slug sanitization, and file exports execute **100% locally in your browser**. Zero CMS content is ever uploaded to external servers or analytics services. Optional Pro license validation goes directly to Polar.sh with only your license key and organization ID (7-day `localStorage` offline grace). See [PRIVACY.md](../../../PRIVACY.md#33-framer-marketplace-browser-local-framer-plugins).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **Framer Overview:** [docs/framer/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
