# Subscription & Usage-Based Billing

> **Domain**: SaaS & Billing · **Path**: `saas-and-billing/billing/` · **Tags**: `billing`, `subscriptions`, `metering`, `usage-based`, `killbill`, `lago`, `postgresql`

Reusable subscription & usage-metering PostgreSQL schema plus Kill Bill and Lago billing engines.

## What This Category Contains

- [`schemas/subscription-metering.sql`](./schemas/subscription-metering.sql) - Plans, subscriptions, idempotent usage events, and webhook log schema

## When to Use What

| Option | License | Best For |
| :--- | :--- | :--- |
| **PostgreSQL Schema + Stripe/Razorpay** | MIT | Most B2B/B2C SaaS apps (<100M events/mo) |
| **Kill Bill** | Apache-2.0 | Enterprise recurring billing, dunning, invoicing |
| **Lago** | AGPL-3.0 | High-volume usage-based metering & tiered pricing |

## How It Works (Architecture)

```mermaid
erDiagram
  BILLING_PLANS ||--o{ BILLING_SUBSCRIPTIONS : defines
  BILLING_SUBSCRIPTIONS ||--o{ BILLING_USAGE_EVENTS : meters
  BILLING_WEBHOOK_EVENTS }o--|| BILLING_SUBSCRIPTIONS : updates
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/subscription-metering.sql`)

## Setup & Quickstart

```bash
psql "$DATABASE_URL" -f saas-and-billing/billing/schemas/subscription-metering.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [killbill/killbill](https://github.com/killbill/killbill) | `Apache-2.0` | Java | 5.9k | Open-Source Subscription Billing & Payments Platform |
| [getlago/lago](https://github.com/getlago/lago) | `AGPL-3.0` | Go | 11.0k | Billing and monetization for AI and software companies. Real-time metering, pricing, billing and invoi... |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
