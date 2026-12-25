# Customer Relationship Management (CRM)

> **Domain**: Commerce & Business Apps · **Path**: `commerce/crm/` · **Tags**: `crm`, `twenty`, `krayin`, `contacts`, `pipelines`, `postgresql`

Multi-tenant CRM PostgreSQL schema, pipeline modeling, and open-source CRM references (Twenty, Krayin, SuiteCRM, EspoCRM).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/atomic-crm/`](./examples/atomic-crm/) - Vendored Atomic CRM: React + shadcn-admin-kit + Supabase starter (`MIT`)
- [`schemas/crm-core.sql`](./schemas/crm-core.sql) - Multi-tenant PostgreSQL schema for Companies, Contacts, Deals, and Activities

## When to Use What

| CRM | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **Twenty** | TypeScript / React / NestJS | AGPL-3.0 | Modern Salesforce/HubSpot alternative (self-host via Docker) |
| **Krayin** | PHP / Laravel | MIT | Permissive Laravel CRM if you want to fork/extend code |
| **EspoCRM / SuiteCRM** | PHP | AGPL-3.0 | Established self-hosted enterprise CRM |

## How It Works (Architecture)

```mermaid
erDiagram
  CRM_WORKSPACES ||--o{ CRM_COMPANIES : owns
  CRM_COMPANIES ||--o{ CRM_CONTACTS : employs
  CRM_PIPELINE_STAGES ||--o{ CRM_DEALS : categorizes
  CRM_DEALS ||--o{ CRM_ACTIVITIES : logs
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/crm-core.sql`)

## Setup & Quickstart

```bash
# Apply reusable multi-tenant CRM schema
psql "$DATABASE_URL" -f commerce/crm/schemas/crm-core.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [sneg55/awesome-open-source-crm](https://github.com/sneg55/awesome-open-source-crm) | `CC0-1.0` | Python | 24 | A curated list of self-hostable open source CRM and personal relationship management software. |
| [marmelab/atomic-crm](https://github.com/marmelab/atomic-crm) | `MIT` | TypeScript | 1.5k | **Vendored** at [`examples/atomic-crm/`](./examples/atomic-crm/) - A full-featured CRM built with React, shadcn/ui, and Supabase. |
| [frappe/crm](https://github.com/frappe/crm) | `AGPL-3.0` | JavaScript | 4.2k | Fully featured, open source CRM |
| [twentyhq/twenty](https://github.com/twentyhq/twenty) | `AGPL-3.0` | TypeScript | 62.5k | The open alternative to Salesforce, designed for AI. |
| [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | `MIT` | PHP | 24.4k | Krayin CRM is Free & Open Source CRM Built with Laravel for Customer, Lead, and Sales Management. |
| [salesagility/SuiteCRM](https://github.com/SuiteCRM/SuiteCRM) | `AGPL-3.0` | PHP | 5.9k | SuiteCRM - Open source CRM for the world |
| [espocrm/espocrm](https://github.com/espocrm/espocrm) | `AGPL-3.0` | PHP | 3.7k | EspoCRM – Open Source CRM Application |
<!-- collection:start -->
## Collected Resources

7 resources from the source collection, 1 with code in this repo. Licences were read from each repo's licence file, not from its description.

### CRM, support, and customer engagement

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [freescout-help-desk/freescout](https://github.com/freescout-help-desk/freescout) | Shared email inbox, ticketing, knowledge base, and workflows. | `AGPL-3.0` | 4.7k | - | Link only (licence) |
| [zammad/zammad](https://github.com/zammad/zammad) | Omnichannel help desk with email, chat, telephony, SLA, and reporting. | `AGPL-3.0` | 6.2k | - | Link only (licence) |
| [erxes/erxes](https://github.com/erxes/erxes) | Marketing, sales, and support CRM with inbox, pipelines, and automation. | `No licence file` | 4.1k | - | Link only (licence) |
| [twentyhq/twenty](https://github.com/twentyhq/twenty) | Modern CRM with contacts, companies, pipelines, workflows, and custom objects. | `AGPL-3.0 + Commercial` | 62.7k | - | Link only (licence) |
| [SuiteCRM/SuiteCRM](https://github.com/SuiteCRM/SuiteCRM) | CRM with accounts, contacts, leads, campaigns, and email marketing. | `AGPL-3.0` | 5.9k | - | Link only (licence); listed as `salesagility/SuiteCRM` |
| [espocrm/espocrm](https://github.com/espocrm/espocrm) | CRM with contacts, leads, opportunities, email, and workflow automation. | `AGPL-3.0` | 3.8k | - | Link only (licence) |
| [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | Laravel CRM with leads, quotes, activities, and email. | `MIT` | 24.4k | [`vendored/laravel-crm`](vendored/laravel-crm/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
