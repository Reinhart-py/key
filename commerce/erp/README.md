# Enterprise Resource Planning (ERP) & Accounting Engines

> **Domain**: Commerce & Business Apps · **Path**: `commerce/erp/` · **Tags**: `erp`, `accounting`, `erpnext`, `odoo`, `aureuserp`, `ledgersmb`, `hledger`, `double-entry`, `postgresql`

Double-entry ledger & inventory SQL schema, AureusERP (`MIT`) plugins/structure, and ERP/accounting references (Odoo, ERPNext, LedgerSMB, hledger, ledger).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`schemas/erp-core.sql`](./schemas/erp-core.sql) - Double-entry General Ledger, immutable Stock Ledger, and Invoicing schema
- [`examples/aureuserp/`](./examples/aureuserp/) - Vendored AureusERP (`MIT`) modular Laravel ERP database migrations & Docker config

## When to Use What

| System | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **AureusERP** | PHP / Laravel / Filament | MIT | Permissive modern Laravel ERP modular plugins |
| **ERPNext** | Python / Frappe | GPL-3.0 | Complete open-source ERP, GST/India compliance, manufacturing |
| **Odoo** | Python / PostgreSQL | LGPL-3.0 (Community) | Modular ERP & accounting apps |
| **LedgerSMB / hledger / ledger** | Perl+PG / Haskell / C++ | GPL-2.0 / GPL-3.0 / BSD-3-Clause | Studying double-entry accounting logic |

## How It Works (Architecture)

```mermaid
erDiagram
  ERP_ACCOUNTS ||--o{ ERP_JOURNAL_LINES : records
  ERP_JOURNAL_ENTRIES ||--o{ ERP_JOURNAL_LINES : balances
  ERP_ITEMS ||--o{ ERP_STOCK_LEDGER : tracks
  ERP_WAREHOUSES ||--o{ ERP_STOCK_LEDGER : stores
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/erp-core.sql`)

## Setup & Quickstart

```bash
# Apply double-entry GL, stock ledger, and invoicing schema
psql "$DATABASE_URL" -f commerce/erp/schemas/erp-core.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp) | `MIT` | PHP | 12.5k | **Vendored** at [`examples/aureuserp/`](./examples/aureuserp/) - Free and Open Source ERP software |
| [frappe/erpnext](https://github.com/frappe/erpnext) | `GPL-3.0` | Python | 42.4k | Free and Open Source Enterprise Resource Planning (ERP) |
| [odoo/odoo](https://github.com/odoo/odoo) | `LGPL-3.0` | Python | 56.6k | Odoo. Open Source Apps To Grow Your Business. |
| [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | `GPL-3.0` | PHP | 8.0k | Dolibarr ERP CRM is a modern software package to manage your company or foundation's activity (contact... |
| [axelor/axelor-open-suite](https://github.com/axelor/axelor-open-suite) | `AGPL-3.0` | Java | 997 | The Axelor Open Suite based on Axelor Open Platform |
| [ledgersmb/LedgerSMB](https://github.com/ledgersmb/LedgerSMB) | `GPL-2.0` | Perl | 586 | Double-entry accounting & ERP for the web |
| [simonmichael/hledger](https://github.com/hledgerorg/hledger) | `GPL-3.0` | Haskell | 4.9k | Robust, fast, intuitive plain text accounting tool with CLI, TUI and web interfaces. |
| [ledger/ledger](https://github.com/ledger/ledger) | `BSD-3-Clause` | C++ | 6.1k | Double-entry accounting system with a command-line reporting interface |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
