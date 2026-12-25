# Appointment & Service Scheduling

> **Domain**: Business Operations · **Path**: `business-operations/booking/` · **Tags**: `booking`, `appointments`, `scheduling`, `calendar`, `easyappointments`

Appointment scheduling schema (providers, availability rules, conflict-indexed slots) and Easy!Appointments reference. See also [Cal.com](../../saas-and-billing/saas/README.md).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`schemas/booking-core.sql`](./schemas/booking-core.sql) - Providers, services, availability rules, and appointments PostgreSQL schema

## When to Use What

| Option | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **Easy!Appointments** | PHP / MySQL | GPL-3.0 | Clinics, salons, service providers self-hosting |
| **Cal.com** | Next.js / Prisma | MIT (core) | Multi-tenant SaaS & team scheduling |

## How It Works (Architecture)

```mermaid
erDiagram
  BOOKING_PROVIDERS ||--o{ BOOKING_AVAILABILITY_RULES : defines
  BOOKING_SERVICES ||--o{ BOOKING_APPOINTMENTS : books
  BOOKING_PROVIDERS ||--o{ BOOKING_APPOINTMENTS : serves
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/booking-core.sql`)

## Setup & Quickstart

```bash
psql "$DATABASE_URL" -f business-operations/booking/schemas/booking-core.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [alextselegidis/easyappointments](https://github.com/alextselegidis/easyappointments) | `GPL-3.0` | PHP | 4.6k | :date: Easy!Appointments - Self Hosted Appointment Scheduler |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
