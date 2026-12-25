# Point of Sale (POS) & India GST Billing

> **Domain**: Commerce & Business Apps · **Path**: `commerce/pos-and-billing/` · **Tags**: `pos`, `gst`, `india-gst`, `hsn`, `gstr-1`, `thermal-printing`, `retail`

India GST POS PostgreSQL schema (HSN/SAC, CGST/SGST/IGST) plus offline-first GST POS references (Posnic, CrizaVoise).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`schemas/india-gst-pos.sql`](./schemas/india-gst-pos.sql) - Stores (GSTIN), HSN/SAC Products, and CGST/SGST/IGST Invoice schema

## When to Use What

| Project | Type | License | Key Features |
| :--- | :--- | :--- | :--- |
| **Posnic** | Web / Offline-first POS | AGPL-3.0 | GST invoices, IGST/CGST/SGST, HSN codes, restaurant tables |
| **CrizaVoise** | Desktop POS & GST | AGPL-3.0 | GSTR-1/3B returns, barcode, thermal printing, WhatsApp sharing |

## How It Works (Architecture)

```mermaid
flowchart LR
  Cart["POS Cart + Barcode Scan"] --> Tax{"Interstate Supply?"}
  Tax -->|Same State| Intra["CGST + SGST Split"]
  Tax -->|Different State| Inter["IGST"]
  Intra & Inter --> Inv["GST Invoice + Thermal Receipt + GSTR-1"]
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/india-gst-pos.sql`)

## Setup & Quickstart

```bash
psql "$DATABASE_URL" -f commerce/pos-and-billing/schemas/india-gst-pos.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [posnic/pos](https://github.com/Posnic/POS) | `AGPL-3.0` | JavaScript | 54 | Free offline-first open source POS and billing software for retail and restaurants. AGPL-3.0-only sour... |
| [CRIZA-LABS/crizavoise](https://github.com/CRIZA-LABS/crizavoise) | `AGPL-3.0` | Dart | 0 | Free, open-source billing & invoicing software for PC. Offline GST invoices, keyboard-first fast billi... |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
