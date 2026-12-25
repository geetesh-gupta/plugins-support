# JSON Browser Changelog

## [Unreleased]

## [2027.1.0]

### Added — Flagship 2027 Air-Gapped Pro Workbench Release
- **"Excel for JSON" — Interactive Table View 3.0:**
  - Direct inline editing for primitive cells (preserving double-click drill-down for nested objects and arrays), type-aware numeric/boolean/string column sorting, and live search/column filtering with real-time row counts.
  - **Per-Column Statistics & Aggregations:** Instant offline Count, Non-Null, Nulls, Distinct, Sum, Avg, Min, Max, Median, and Top-3 Frequent Values across visible rows (opens straight into Table View).
  - **Bulk Find & Replace:** Literal or regex find-and-replace across one or all columns with live match preview and automatic JSON type preservation (`number`, `boolean`, `null`).
  - **1-Click Multi-Format Table Export:** Export visible rows as **CSV (Excel UTF-8)**, **Excel/Sheets TSV**, **GitHub-Flavored Markdown**, **SQL `INSERT`**, or **Interactive Offline HTML Table** (with Open in Browser).
- **1-Click Offline PII Redactor & Enterprise Air-Gapped Privacy:**
  - Locally detect and sanitize sensitive keys (plus custom user-defined keys), emails, JWTs, API tokens, Luhn-validated credit cards, SSNs, phones, and IPv4 addresses across **Mask**, **Partial**, and **Deterministic SHA-256 Anonymize** modes — 100% locally with zero outbound network requests.
  - Added in-plugin **Air-Gapped Privacy & Security Info** dialog (with 1-click Copy Summary for InfoSec) and `SECURITY_AND_PRIVACY.md` whitepaper documenting zero network calls, zero telemetry, XXE hardening, and JetBrains License Vault compatibility.
- **Semantic JSON Diff 2.0 & VCS Compare:**
  - Side-by-side semantic comparison with **Ignore Keys** (`timestamp`, `requestId`), **Array Matching by ID Key**, **Ignore Array Order**, live `+Added / -Removed / ~Modified` summaries, and export to **RFC 6902 JSON Patch** or **100% self-contained Offline HTML Diff Reports**.
  - Right-click any two JSON files → **Compare JSONs in JSON Browser**, right-click any JSON file / selection → **Compare with Clipboard**, or right-click a modified file → **Semantic Diff with VCS Base**.
- **Live JSONPath & JMESPath Query Workbench + Team Presets:**
  - Full offline **JSONPath** (including dot-bracket root array filters `$.[?(@.score >= 85 && @.active == true)].name`, `..recursive`, slices) and **JMESPath** (`items[?active] | [*].{user: name, pts: score}`, `sort_by`, `length`, `max`, `min`, `join`) with 1-click **Open Result as Table**, right-click **Copy JSONPath**, and Git-shareable `.json` **Team Query Presets**.
- **NDJSON / JSONL Log Explorer & Console Log Extractor:**
  - Open `.jsonl` / `.ndjson` files or clipboard logs straight into Table View, and right-click Run/Debug Console output or Editor log lines → **Extract JSON from Logs in JSON Browser** (handles log prefixes, stack traces, and escaped `\"json\"` strings).
- **Malformed JSON Auto-Repair, Bidirectional Format Converter & Offline JWT Inspector:**
  - 1-click repair for escaped log strings, comments, single quotes, Python/JS literals (`True`, `False`, `None`, `undefined`), unquoted keys, trailing commas, and truncated payloads.
  - Convert JSON offline to/from **YAML**, **TOML**, **XML (XXE-hardened)**, **Java `.properties`**, **Base64**, and **Interactive HTML**.
  - Decode raw, `Bearer`, or embedded **JWT tokens** offline with UTC timestamps and expiry status.
- **Typed Model Codegen, JSON Schema Draft 2020-12, Mock Generator & Payload Profiler:**
  - Generate **Java Records (Jackson)**, **Kotlin Data Classes (`@Serializable`)**, **TypeScript Interfaces**, **Go Structs**, and **Python Dataclasses**.
  - Infer Draft 2020-12 JSON Schemas, validate offline, and generate deterministic single or N-row **Mock JSON** datasets straight into Table View.
  - Profile exact UTF-8 byte totals, nesting depth, node counts, and Top-20 heaviest JSONPath subtrees offline.
- **Compact Adaptive Sidebar UI:**
  - Consolidated secondary tools into a single-row **More Tools (`⋯`)** menu, added **Copyable Error Bars**, custom **Tab Renaming**, and a polite, one-time, permanently dismissible local milestone feedback notification.

## [2026.1.0]

### Added
- Full compatibility across JetBrains IDEs 2025.1 through 2026.3+ (IntelliJ IDEA, WebStorm, PyCharm, GoLand, Rider, DataGrip, PhpStorm, Android Studio, CLion, and RustRover).
- Native **Open in JSON Browser** action for `.json`, `.json5`, `.jsonc`, and `.geojson` files from Project View and Editor menus.
- Native **Open Selection in JSON Browser** action from any Editor context menu.
- Multi-tab closeable workspace with **New Tab (+)** and **Open Clipboard in JSON Browser** actions in the tool window header and Tools menu.

### Fixed
- Fixed `Editor` memory leak when switching views or closing tabs by releasing editors cleanly on disposal.
- Eliminated UI freezes while editing large JSON documents by moving syntax validation to a debounced background thread.
- Fixed Table View crashes on primitive arrays, null values, mixed arrays, and root primitives, and deduplicated table columns reliably.
- Fixed diff mode timing race when toggling side-by-side comparison.
- Fixed empty JSON object serialization in Tree View and pagination slicing bug.
- Fixed syntax error highlighting crash when an error occurred at line 1 or end-of-file.

### Changed
- Removed legacy unused dependencies and Swing `.form` bindings for a smaller, faster, dynamic-reload-friendly plugin bundle.
- Notice: Upcoming `2027.1.0` flagship Pro Workbench release brings Table View 3.0, Offline PII Redaction, Semantic Diff 2.0, JSONPath/JMESPath, NDJSON/Console Extractor, Format Converters, JWT Inspector, Schema/Mock Gen, Codegen, and Payload Profiler alongside an updated subscription pricing tier (`$2.50/mo` Individual, `$4.90/mo` Organization) with full advance notice per JetBrains Marketplace guidelines.

## [2024.1.1]

- Introduced support for viewing JSON data in three different views:
    - JSON view
    - Table view
    - Tree view
- Comparison feature: Ability to compare two JSON files to identify differences (nodes added, removed, modified).
- Double-click to edit: In table view, double-click on a JSON element to open it in a subpanel, allowing users to view
  and edit JSON data in various view modes.
- Nested JSON support: Users can explore and edit deeply nested JSON structures from within the table view.
- Offline functionality: Full offline processing ensures privacy and security for corporate use, preventing data from
  being copied or sent to online services.
- On-device processing: All operations are performed locally on the user’s machine to safeguard sensitive data.
