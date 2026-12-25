# Customer Helpdesk, Ticketing & SLA

> **Domain**: Business Operations · **Path**: `business-operations/helpdesk/` · **Tags**: `helpdesk`, `ticketing`, `sla`, `zammad`, `libredesk`, `helpy`, `support`

Multi-channel helpdesk systems (Zammad, Libredesk, Frappe Helpdesk, Helpy, Open-HelpDesk) and a core Ticketing/SLA schema. See also [Chatwoot](../../ai-and-agents/chatbots/README.md).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`schemas/helpdesk-core.sql`](./schemas/helpdesk-core.sql) - Tickets, SLA policies, and conversation messages schema

## When to Use What

| Platform | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **Libredesk** | Go / Single Binary | AGPL-3.0 | Ultra-lightweight self-hosted ticketing |
| **Zammad** | Rails / PostgreSQL | AGPL-3.0 | Full omnichannel email, chat, phone & social helpdesk |
| **Helpy** | Rails | MIT | Permissive Rails ticketing & knowledge base |
| **Frappe Helpdesk / Open-HelpDesk** | Frappe / TypeScript | AGPL-3.0 | SLA tracking, customer portal & KB |

## How It Works (Architecture)

```mermaid
erDiagram
  HD_SLA_POLICIES ||--o{ HD_TICKETS : governs
  HD_TICKETS ||--o{ HD_MESSAGES : contains
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/helpdesk-core.sql`)

## Setup & Quickstart

```bash
psql "$DATABASE_URL" -f business-operations/helpdesk/schemas/helpdesk-core.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [zammad/zammad](https://github.com/zammad/zammad) | `AGPL-3.0` | Ruby | 6.2k | Zammad is a web based open source helpdesk/customer support system. |
| [abhinavxd/libredesk](https://github.com/abhinavxd/libredesk) | `AGPL-3.0` | Go | 5.7k | Open-source, self-hosted customer support desk in a single binary. A lightweight alternative to Interc... |
| [frappe/helpdesk](https://github.com/frappe/helpdesk) | `AGPL-3.0` | Vue | 3.6k | Modern, Streamlined, Free and Open Source Customer Service Software |
| [helpyio/helpy](https://github.com/helpyio/helpy) | `MIT` | Ruby | 2.5k | Helpy is a modern, open source helpdesk customer support application. Features include knowledgebase, ... |
| [Open-HelpDesk/open-helpdesk](https://github.com/Open-HelpDesk/open-helpdesk) | `AGPL-3.0 / EE License` | TypeScript | 7 | Modern open source helpdesk: ticketing, email, automations, SLA, knowledge base & customer portal. AGP... |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
