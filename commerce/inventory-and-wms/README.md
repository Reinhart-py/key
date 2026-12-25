# Inventory Control & Warehouse Management (WMS)

> **Domain**: Commerce & Business Apps · **Path**: `commerce/inventory-and-wms/` · **Tags**: `inventory`, `wms`, `warehouse`, `inventree`, `modernwms`, `greaterwms`, `stock`

Multi-warehouse bin/lot WMS PostgreSQL schema plus InvenTree, ModernWMS, GreaterWMS, Inventoros, and OpenBoxes.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`schemas/wms-core.sql`](./schemas/wms-core.sql) - Warehouses, Bin Locations, SKUs, Lot Quants, and Stock Moves schema

## When to Use What

| System | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **InvenTree** | Python / Django | MIT | Electronic parts, BOMs, and stock control |
| **ModernWMS / GreaterWMS** | .NET+Vue / Python+Quasar | Apache-2.0 | Multi-warehouse WMS & barcode flows |
| **Inventoros** | Laravel 13 + Inertia + Vue 3 | AGPL-3.0 | Modern multi-warehouse PO/SO/returns/audits |
| **OpenBoxes** | Grails / Java | EPL-1.0 | Healthcare & supply-chain stock tracking |

## How It Works (Architecture)

```mermaid
erDiagram
  WMS_WAREHOUSES ||--o{ WMS_LOCATIONS : contains
  WMS_SKUS ||--o{ WMS_STOCK_QUANTS : stored_in
  WMS_LOCATIONS ||--o{ WMS_STOCK_QUANTS : holds
  WMS_SKUS ||--o{ WMS_STOCK_MOVES : moves
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/wms-core.sql`)

## Setup & Quickstart

```bash
psql "$DATABASE_URL" -f commerce/inventory-and-wms/schemas/wms-core.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [inventree/InvenTree](https://github.com/inventree/InvenTree) | `MIT` | Python | 8.2k | Open Source Inventory Management System |
| [Inventoros/Inventoros](https://github.com/Inventoros/Inventoros) | `AGPL-3.0` | PHP | 128 | Open source PHP based Inventory / WMS management for the rest of us |
| [fjykTec/ModernWMS](https://github.com/fjykTec/ModernWMS) | `Apache-2.0` | Vue | 1.8k | The open source simple and complete warehouse management system is derived from our many years of expe... |
| [GreaterWMS/GreaterWMS](https://github.com/GreaterWMS/GreaterWMS) | `Apache-2.0` | Python | 4.5k | This Inventory management system is the currently Ford Asia Pacific after-sales logistics warehousing ... |
| [openboxes/openboxes](https://github.com/openboxes/openboxes) | `EPL-1.0` | Groovy | 948 | OpenBoxes is a warehouse management system designed to manage inventory and track stock movements for ... |
<!-- collection:start -->
## Collected Resources

6 resources from the source collection, 2 with code in this repo. Licences were read from each repo's licence file, not from its description.

### PIM, inventory, warehouse, and planning

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [akeneo/pim-community-dev](https://github.com/akeneo/pim-community-dev) | Product information management with attributes, families, variants, imports, and exports. | `OSL-3.0` | 1.1k | - | Link only (licence) |
| [pimcore/pimcore](https://github.com/pimcore/pimcore) | PIM, MDM, DAM, and digital commerce data platform. | `Pimcore Open Core licence` | 3.9k | - | Link only (licence) |
| [atrocore/atrocore](https://github.com/atrocore/atrocore) | PIM with catalogs, attributes, variants, imports, and exports. | `GPL-3.0` | 253 | - | Link only (licence) |
| [openboxes/openboxes](https://github.com/openboxes/openboxes) | Inventory and warehouse management with stock movements, locations, and purchase orders. | `EPL-1.0` | 950 | - | Link only (licence) |
| [inventree/InvenTree](https://github.com/inventree/InvenTree) | Inventory management with parts, stock, suppliers, purchase orders, and barcodes. | `MIT` | 8.2k | [`vendored/InvenTree`](vendored/InvenTree/) | **In this repo** |
| [frePPLe/frepple](https://github.com/frePPLe/frepple) | Supply-chain planning, demand forecasting, production, and distribution. | `MIT` | 802 | [`vendored/frepple`](vendored/frepple/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
