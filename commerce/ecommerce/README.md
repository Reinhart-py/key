# Headless Commerce & Storefronts

> **Domain**: Commerce & Business Apps · **Path**: `commerce/ecommerce/` · **Tags**: `ecommerce`, `headless`, `medusa`, `saleor`, `nextjs-commerce`, `storefront`, `cart`

Headless commerce engines (Medusa, Saleor, Spree, Bagisto) and Next.js Commerce storefront template.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/nextjs-commerce/`](./examples/nextjs-commerce/) - Complete Vercel Next.js Commerce storefront (`MIT`)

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
| [jluterek/awesome-ecommerce](https://github.com/jluterek/awesome-ecommerce) | `CC0-1.0` | - | 13 | A curated list of awesome software, libraries, training, and content focussed around ecommerce. |
| [medusajs/medusa](https://github.com/medusajs/medusa) | `MIT (Core) / EE License` | TypeScript | 37.8k | The world's most flexible commerce platform for agents and developers |
| [medusajs/examples](https://github.com/medusajs/examples) | `Unlicensed / Check Upstream` | TypeScript | 288 | All Medusa-related examples. |
| [saleor/saleor](https://github.com/saleor/saleor) | `BSD-3-Clause` | Python | 23.7k | Saleor Core: the high performance, composable, headless commerce API. |
| [spree/spree](https://github.com/spree/spree) | `BSD-3-Clause` | Ruby | 15.9k | Open Source Platform for DTC, B2B Commerce, Marketplaces & Omnichannel. REST APIs, TypeScript SDKs, an... |
| [vendure-ecommerce/vendure](https://github.com/vendurehq/vendure) | `GPL-3.0 / Commercial` | TypeScript | 8.7k | Open-source headless commerce platform built with TypeScript, NestJS, React, and GraphQL |
| [bagisto/bagisto](https://github.com/bagisto/bagisto) | `MIT` | PHP | 28.6k | Open Source eCommerce & Multi-Vendor Marketplace Platform Built with Laravel for Enterprise-Scale Comm... |
| [woocommerce/woocommerce](https://github.com/woocommerce/woocommerce) | `GPL-2.0` | PHP | 10.6k | A customizable, open-source ecommerce platform built on WordPress. Build any commerce solution you can... |
| [shopware/shopware](https://github.com/shopware/shopware) | `MIT` | PHP | 3.5k | Shopware 6 is an open commerce platform based on Symfony Framework and Vue and supported by a worldwid... |
| [nopCommerce/nopCommerce](https://github.com/nopCommerce/nopCommerce) | `Unavailable (gh: Not Found (HTTP 404))` | - | - | Upstream check failed: `gh: Not Found (HTTP 404)` |
| [vercel/commerce](https://github.com/vercel/commerce) | `MIT` | TypeScript | 14.3k | **Vendored** at [`examples/nextjs-commerce/`](./examples/nextjs-commerce/) - Next.js Commerce |
<!-- collection:start -->
## Collected Resources

38 resources from the source collection, 17 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Production applications worth studying

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [medusajs/medusa](https://github.com/medusajs/medusa) | Node.js and TypeScript headless commerce. Modular commerce modules, workflows, admin API, store API, events, and plugin architecture. | `MIT + Enterprise` | 37.9k | - | Link only (licence) |
| [saleor/saleor](https://github.com/saleor/saleor) | Python, Django, GraphQL. Multi-channel commerce, checkout, promotions, permissions, dashboard, and webhooks. | `BSD-3-Clause` | 23.7k | [`vendored/saleor`](../../saas-and-billing/saas/vendored/saleor/) | **In this repo** |
| [bagisto/bagisto](https://github.com/bagisto/bagisto) | Laravel shop with multi-store, inventory, taxes, REST and GraphQL APIs. The multi-vendor marketplace is a separate product. | `MIT` | 28.6k | [`vendored/bagisto`](../../saas-and-billing/saas/vendored/bagisto/) | **In this repo** |

### Documents, meetings, tax, shipping, and identity

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [goshippo/shippo-python-sdk](https://github.com/goshippo/shippo-python-sdk) | Multi-carrier shipping rates, labels, tracking, and address validation. | `MIT` | 18 | [`vendored/shippo-python-sdk`](../../data-and-backend/integrations/vendored/shippo-python-sdk/) | **In this repo**; listed as `goshippo/shippo-python` |

### Documentation search and AI retrieval

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [typesense/typesense](https://github.com/typesense/typesense) | Typo-tolerant search with faceting, geosearch, and vector search. | `GPL-3.0` | 27.3k | - | Link only (licence) |
| [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) | Fast search with typo tolerance, filtering, and AI-powered hybrid search. | `MIT + BUSL-1.1` | 60.3k | - | Link only (licence) |

### Complete commerce platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [vendurehq/vendure](https://github.com/vendurehq/vendure) | Headless commerce with NestJS, GraphQL, plugins, promotions, multi-channel, and React admin. | `GPL-3.0 / Commercial` | 8.7k | - | Link only (licence) |
| [spree/spree](https://github.com/spree/spree) | DTC, B2B, marketplace, and omnichannel commerce with REST APIs, seller onboarding, commissions, and payouts. | `BSD-3-Clause` | 15.9k | [`vendored/spree`](vendored/spree/) | **In this repo** |
| [Sylius/Sylius](https://github.com/Sylius/Sylius) | Symfony commerce with products, variants, orders, promotions, payments, and shipping. | `MIT` | 8.6k | [`vendored/Sylius`](vendored/Sylius/) | **In this repo** |
| [magento/magento2](https://github.com/magento/magento2) | Enterprise-grade catalog, B2B, multi-store, checkout, promotions, and extensive extensions. | `OSL-3.0` | 12.2k | - | Link only (licence) |
| [woocommerce/woocommerce](https://github.com/woocommerce/woocommerce) | WordPress commerce with products, variations, coupons, shipping, taxes, and payments. | `GPL-2.0` | 10.6k | - | Link only (licence) |
| [PrestaShop/PrestaShop](https://github.com/PrestaShop/PrestaShop) | Complete storefront, catalog, orders, taxes, carriers, and module marketplace. | `OSL-3.0` | 9.3k | - | Link only (licence) |
| [shopware/shopware](https://github.com/shopware/shopware) | Headless and traditional commerce with multi-channel, rule builder, and B2B features. | `MIT` | 3.5k | [`vendored/shopware`](vendored/shopware/) | **In this repo** |
| [nopSolutions/nopCommerce](https://github.com/nopSolutions/nopCommerce) | ASP.NET commerce with catalog, checkout, discounts, multi-store, and plugins. | `nopCommerce Public (GPL-3.0 based)` | 10.2k | - | Link only (licence) |
| [opencart/opencart](https://github.com/opencart/opencart) | Storefront, catalog, orders, taxes, coupons, and extension marketplace. | `GPL-3.0` | 8.3k | - | Link only (licence) |
| [drupalcommerce/commerce](https://github.com/drupalcommerce/commerce) | Commerce modules for Drupal with products, carts, checkout, payments, and taxes. | `No licence file` | 354 | - | Link only (licence); listed as `drupal-commerce/drupal-commerce` |
| [odoo/odoo](https://github.com/odoo/odoo) | ERP plus eCommerce, inventory, accounting, POS, manufacturing, and subscriptions. | `LGPL-3.0` | 56.7k | - | Link only (licence) |
| [frappe/erpnext](https://github.com/frappe/erpnext) | ERP with commerce, inventory, warehouse, accounting, taxes, and subscriptions. | `GPL-3.0` | 42.5k | - | Link only (licence) |
| [grandnode/grandnode2](https://github.com/grandnode/grandnode2) | ASP.NET Core commerce with multi-store, catalog, checkout, and plugins. | `GPL-3.0` | 1.3k | - | Link only (licence) |

### Marketplaces and multi-vendor systems

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [sharetribe/sharetribe](https://github.com/sharetribe/sharetribe) | Peer-to-peer marketplace with listings, bookings, payments, and profiles. | `Sharetribe Community licence` | 2.5k | - | Link only (licence) |
| [Cocolabs-SAS/cocorico](https://github.com/Cocolabs-SAS/cocorico) | Symfony marketplace for time-based services: bookings, fees and refund rules. No Stripe code; payment is left to you. | `MIT` | 874 | [`vendored/cocorico`](vendored/cocorico/) | **In this repo** |
| [getdokan/dokan](https://github.com/getdokan/dokan) | WooCommerce multi-vendor marketplace with seller dashboards, commissions, and withdrawals. | `No licence file` | 285 | - | Link only (licence); listed as `wedevs/dokan` |
| [WCfM/WCfM](https://wordpress.org/plugins/wc-multivendor-marketplace/) | WooCommerce multi-vendor marketplace with vendor stores, commissions, and shipping. | - | - | - | **Unavailable**: the listed repo returns 404; link goes to the official source |
| [cs-cart/cs-cart](https://www.cs-cart.com/) | Multi-vendor marketplace and eCommerce platform with vendor plans and commissions. | - | - | - | **Unavailable**: the listed repo returns 404; link goes to the official source |

### Storefronts and headless implementations

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [vercel/commerce](https://github.com/vercel/commerce) | Next.js commerce starter with product pages, cart, search, and checkout patterns. | `MIT` | 14.3k | [`examples/nextjs-commerce`](examples/nextjs-commerce/) | **In this repo**; archived upstream |
| [medusajs/nextjs-starter-medusa](https://github.com/medusajs/nextjs-starter-medusa) | Next.js storefront using Medusa APIs with cart, checkout, and account flows. | `MIT` | 2.8k | [`vendored/nextjs-starter-medusa`](vendored/nextjs-starter-medusa/) | **In this repo**; archived upstream |
| [saleor/saleor-storefront](https://github.com/saleor/saleor-storefront) | Next.js storefront for Saleor with catalog, cart, checkout, and account pages. | `BSD-3-Clause` | 773 | [`vendored/saleor-storefront`](vendored/saleor-storefront/) | **In this repo**; archived upstream |
| [bagisto/nextjs-commerce](https://github.com/bagisto/nextjs-commerce) | Headless Bagisto storefront with modern Next.js patterns. | `MIT` | 6.6k | [`vendored/nextjs-commerce`](vendored/nextjs-commerce/) | **In this repo** |
| [Shopify/hydrogen](https://github.com/Shopify/hydrogen) | React framework for Shopify storefronts with cart, search, and customer accounts. | `MIT` | 2.2k | [`vendored/hydrogen`](vendored/hydrogen/) | **In this repo** |
| [vendurehq/storefront](https://github.com/vendurehq/storefront) | Empty Next.js monorepo scaffold. No catalog, cart or checkout code. | `MIT` | 1 | [`vendored/storefront`](vendored/storefront/) | **In this repo**; archived upstream; listed as `vendure-ecommerce/storefront` |
| [scottyzen/woonuxt](https://github.com/scottyzen/woonuxt) | Nuxt storefront for WooCommerce with cart, checkout, and product filtering. | `GPL-3.0` | 973 | - | Link only (licence); listed as `woonuxt/woonuxt` |

### Additional commerce platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [solidusio/solidus](https://github.com/solidusio/solidus) | Rails commerce with products, variants, orders, promotions, payments, and extensions. | `BSD-3-Clause` | 5.4k | [`vendored/solidus`](vendored/solidus/) | **In this repo** |
| [oroinc/orocommerce](https://github.com/oroinc/orocommerce) | B2B commerce with catalogs, price lists, quotes, RFQs, and customer hierarchies. | `OSL-3.0` | 212 | - | Link only (licence) |
| [aimeos/aimeos](https://github.com/aimeos/aimeos) | Laravel and Symfony commerce with catalog, cart, checkout, and admin. | `MIT` | 5.5k | [`vendored/aimeos`](vendored/aimeos/) | **In this repo** |

### Payments, shipping, tax, search, and recommendations

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [Stripe Connect](https://stripe.com/connect) | Marketplace payouts, seller onboarding, KYC, split payments, and refunds. | - | - | - | Hosted service or external site |
| [EasyPost](https://www.easypost.com/) | Shipping API with carrier rates, labels, tracking, and insurance. | - | - | - | Hosted service or external site |
| [yolk/valvat](https://github.com/yolk/valvat) | EU VAT number validation and VAT information exchange. | `MIT` | 336 | [`vendored/valvat`](vendored/valvat/) | **In this repo**; listed as `vatstack/valvat` |
| [metarank/metarank](https://github.com/metarank/metarank) | Personalized product ranking and recommendations from behavioral events. | `Apache-2.0` | 2.5k | [`vendored/metarank`](vendored/metarank/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
