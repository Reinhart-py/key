# Subscription & Usage-Based Billing

> **Domain**: SaaS & Billing · **Path**: `saas-and-billing/billing/` · **Tags**: `billing`, `subscriptions`, `metering`, `usage-based`, `killbill`, `lago`, `postgresql`

Reusable subscription & usage-metering PostgreSQL schema plus Kill Bill and Lago billing engines.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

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
<!-- collection:start -->
## Collected Resources

12 resources from the source collection, 6 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Subscription and usage billing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [getlago/lago](https://github.com/getlago/lago) | Usage-based and subscription billing with metering, plans, coupons, credits, invoices, and payment-provider integration. | `AGPL-3.0` | 11.0k | - | Link only (licence) |
| [killbill/killbill](https://github.com/killbill/killbill) | Subscription billing, invoicing, payments, entitlements, dunning, and plugin-based gateways. | `Apache-2.0` | 5.9k | [`vendored/killbill`](vendored/killbill/) | **In this repo** |
| [meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) | Usage-based, subscription, and hybrid billing with metering, credits, quotes, invoicing, and payments. | `AGPL-3.0` | 1.4k | - | Link only (licence) |
| [polarsource/polar](https://github.com/polarsource/polar) | Merchant-of-record billing with subscriptions, usage metering, checkout, licenses, and benefits. | `Apache-2.0` | 10.6k | [`vendored/polar`](vendored/polar/) | **In this repo** |
| [flexprice/flexprice](https://github.com/flexprice/flexprice) | Usage-based pricing, metering, entitlements, credits, and invoicing. | `AGPL-3.0` | 6.9k | - | Link only (licence) |
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | Real-time usage metering and event aggregation for usage-based billing. | `Apache-2.0` | 2.5k | [`vendored/openmeter`](vendored/openmeter/) | **In this repo** |

### Invoicing and accounting applications

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja) | Invoices, quotes, payments, recurring billing, expenses, and client portals. | `Elastic-2.0` | 10.8k | - | Link only (licence) |
| [akaunting/akaunting](https://github.com/akaunting/akaunting) | Accounting, invoicing, expenses, banking, and reporting for small businesses. | `BUSL-1.1` | 10.4k | - | Link only (licence) |
| [crater-invoice-inc/crater](https://github.com/crater-invoice-inc/crater) | Invoicing, estimates, expenses, payments, and recurring invoices. | `AGPL-3.0` | 8.4k | - | Link only (licence); listed as `crater-invoice/crater` |
| [Paymenter/Paymenter](https://github.com/Paymenter/Paymenter) | Billing and client management for hosting and digital services, with multiple gateways. | `MIT` | 2.9k | [`vendored/Paymenter`](vendored/Paymenter/) | **In this repo** |
| [SolidInvoice/SolidInvoice](https://github.com/SolidInvoice/SolidInvoice) | Invoicing, quotes, clients, payments, and recurring invoices. | `MIT` | 1.0k | [`vendored/SolidInvoice`](vendored/SolidInvoice/) | **In this repo** |
| [btcpayserver/btcpayserver](https://github.com/btcpayserver/btcpayserver) | Self-hosted Bitcoin and Lightning payments, checkout, invoices, and accounting integrations. | `MIT` | 8.0k | [`vendored/btcpayserver`](vendored/btcpayserver/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
