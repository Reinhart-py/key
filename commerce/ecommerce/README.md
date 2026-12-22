# Headless Commerce & Storefronts

> **Domain**: Commerce & Business Apps · **Path**: `commerce/ecommerce/` · **Tags**: `ecommerce`, `headless`, `medusa`, `saleor`, `nextjs-commerce`, `storefront`, `cart`

Headless commerce engines (Medusa, Saleor, Spree, Bagisto) and Next.js Commerce storefront template.

## What This Category Contains

- [`examples/nextjs-commerce/`](./examples/nextjs-commerce/) — Complete Vercel Next.js Commerce storefront (`MIT`)

## When to Use What

| Platform | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **Medusa** | TypeScript / Node.js | MIT (core) | Customizable headless commerce, plugins, Indian Razorpay flows |
| **Saleor** | Python / Django / GraphQL | BSD-3-Clause | High-scale GraphQL headless commerce |
| **Next.js Commerce** | Next.js / React | MIT | Fast modern storefront reference UI |
| **Bagisto / Shopware** | PHP / Laravel / Symfony | MIT | Full-featured storefront + admin ecosystems |

## How It Works (Architecture)

```mermaid
flowchart LR
  SF["Next.js Storefront"] -->|REST / GraphQL| Engine["Medusa / Saleor Core"]
  Engine --> DB[("PostgreSQL")]
  Engine --> Cache[("Valkey / Redis")]
  Engine --> PG["Razorpay / Stripe"]
```

## Dependencies & Prerequisites

- Node.js 20+ (Next.js Commerce / Medusa)
- PostgreSQL & Redis/Valkey

## Setup & Quickstart

```bash
cd commerce/ecommerce/examples/nextjs-commerce
npm install
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [jluterek/awesome-ecommerce](https://github.com/jluterek/awesome-ecommerce) | `CC0-1.0` | — | 13 | A curated list of awesome software, libraries, training, and content focussed around ecommerce. |
| [medusajs/medusa](https://github.com/medusajs/medusa) | `MIT (Core) / EE License` | TypeScript | 37.8k | The world's most flexible commerce platform for agents and developers |
| [medusajs/examples](https://github.com/medusajs/examples) | `Unlicensed / Check Upstream` | TypeScript | 288 | All Medusa-related examples. |
| [saleor/saleor](https://github.com/saleor/saleor) | `BSD-3-Clause` | Python | 23.7k | Saleor Core: the high performance, composable, headless commerce API. |
| [spree/spree](https://github.com/spree/spree) | `BSD-3-Clause` | Ruby | 15.9k | Open Source Platform for DTC, B2B Commerce, Marketplaces & Omnichannel. REST APIs, TypeScript SDKs, an... |
| [vendure-ecommerce/vendure](https://github.com/vendurehq/vendure) | `GPL-3.0 / Commercial` | TypeScript | 8.7k | Open-source headless commerce platform built with TypeScript, NestJS, React, and GraphQL |
| [bagisto/bagisto](https://github.com/bagisto/bagisto) | `MIT` | PHP | 28.6k | Open Source eCommerce & Multi-Vendor Marketplace Platform Built with Laravel for Enterprise-Scale Comm... |
| [woocommerce/woocommerce](https://github.com/woocommerce/woocommerce) | `GPL-2.0` | PHP | 10.6k | A customizable, open-source ecommerce platform built on WordPress. Build any commerce solution you can... |
| [shopware/shopware](https://github.com/shopware/shopware) | `MIT` | PHP | 3.5k | Shopware 6 is an open commerce platform based on Symfony Framework and Vue and supported by a worldwid... |
| [nopCommerce/nopCommerce](https://github.com/nopCommerce/nopCommerce) | `Unavailable (gh: Not Found (HTTP 404))` | — | — | Upstream check failed: `gh: Not Found (HTTP 404)` |
| [vercel/commerce](https://github.com/vercel/commerce) | `MIT` | TypeScript | 14.3k | **Vendored** at [`examples/nextjs-commerce/`](./examples/nextjs-commerce/) — Next.js Commerce |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
