# Parent-Child Ticket Dependency Guard

![Platform](https://img.shields.io/badge/platform-Freshworks%20v3.0-25C16F)
![Products](https://img.shields.io/badge/products-Freshservice-1F6FEB)
![Pricing](https://img.shields.io/badge/pricing-%242%2Fagent%2Fmo%20(14d%20trial)%20or%20%2429%2Faccount-1F6FEB)
![Telemetry](https://img.shields.io/badge/telemetry-zero-0E8A16)

Freshservice Platform v3.0 app that prevents premature parent ticket closure while child tickets remain open, visualizes completion progress inside the ticket sidebar, nudges assignees on open children, and optionally auto-advances the parent when the final child completes.

- **App ID:** `fw-parent-child-guard`
- **Publisher:** Geetesh Gupta
- **Products:** Freshservice (`service_ticket`)
- **Pricing:** $2/agent/mo (14-day free trial) or $29/account

## Key Features

- **Real-Time Parent Closure Blocking:** Intercepts `ticket.closeTicketClick` and `ticket.statusChanged` interface events to block agents from resolving or closing a parent ticket while non-terminal child tickets exist — listing the exact open child IDs and subjects.
- **Exempt Ticket Types:** Skip closure blocking for configured ticket types via `exempt_ticket_types` (for example, `Incident`).
- **Admin Role Override:** Allow designated role IDs (`allow_admin_override_role_ids`) to force-close a parent ticket with open children after an explicit warning.
- **Crayons v4 Progress Widget:** Ticket sidebar showing `completed / total Child Tickets Completed`, percentage progress bar, and a color-coded child list with assignee and group IDs.
- **1-Click Nudge:** Sends private reminder notes strictly to open (non-terminal) child tickets via `nudgeOpenChildren`.
- **Serverless Auto-Advance (`onTicketUpdate`):** Posts a summary note and optionally updates the parent ticket to `parent_completed_target_status` when the final open child enters a terminal status (idempotent if the parent is already terminal).
- **Paginated Child Fetching (>30 Children):** Automatically paginates across multiple API pages up to a safety cap so open blockers beyond the first 30 child tickets are never missed.

## Installation Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `domain` | text | *(required)* | Your Freshservice domain (`*.freshservice.com`, without `https://`) |
| `api_key` | text (secure) | *(required)* | Freshservice API key for least-privilege ticket reads, updates, and private notes |
| `terminal_status_ids` | text | `4,5` | Comma-separated status IDs treated as complete (Resolved / Closed) |
| `enforce_block_on_close` | checkbox | `true` | Block parent closure while open child tickets exist |
| `auto_advance_parent_on_all_complete` | checkbox | `false` | Automatically advance parent status when all children complete |
| `parent_completed_target_status` | number | `4` | Status ID applied to the parent when auto-advance is enabled |
| `exempt_ticket_types` | text | `""` | Comma-separated ticket types exempt from closure blocking (e.g., `Incident`) |
| `allow_admin_override_role_ids` | text | `""` | Comma-separated role IDs permitted to force-close with an explicit warning |

## Privacy & Native Execution

Runs **100% natively on Freshworks Platform v3.0** inside your Freshservice instance using least-privilege `config/requests.json` templates restricted to your configured domain. Zero external developer backend servers and zero telemetry. Uninstalling the app removes any stored app data automatically. See [PRIVACY.md](../../../PRIVACY.md#34-freshworks-marketplace-100-native-zero-server-apps).

## Links

- **Changelog:** [CHANGELOG.md](./CHANGELOG.md)
- **Privacy Policy:** [PRIVACY.md](../../../PRIVACY.md)
- **Freshworks Overview:** [docs/freshworks/README.md](../README.md)
- **Report a Bug / Request a Feature:** [GitHub Issues](https://github.com/geetesh-gupta/plugins-support/issues/new/choose)
- **Private Support:** [geeteshgupta98@gmail.com](mailto:geeteshgupta98@gmail.com)
