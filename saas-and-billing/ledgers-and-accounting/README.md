# Ledgers & Accounting

> **Domain**: SaaS & Billing · **Path**: `saas-and-billing/ledgers-and-accounting/` · **Tags**: `ledger`, `double-entry`, `accounting`

Double-entry ledgers and accounting systems.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Programmable ledger API | [formancehq/ledger](https://github.com/formancehq/ledger) ([local](vendored/formancehq-ledger/)) | API-first double entry |
| Very high transfer volume | [tigerbeetle/tigerbeetle](https://github.com/tigerbeetle/tigerbeetle) ([local](vendored/tigerbeetle/)) | Purpose-built database |
| Wallets and balances | [blnkfinance/blnk](https://github.com/blnkfinance/blnk) ([local](vendored/blnk/)) | Fintech primitives |
| Plain-text accounting | [ledger/ledger](https://github.com/ledger/ledger) ([local](vendored/ledger-ledger/)) | Scriptable reports |

## How It Works

```mermaid
graph LR
  Event[Payment event] --> Entry[Balanced debit + credit] --> Ledger[(Append-only ledger)] --> Balance
  Bank[Bank statement] --> Recon[Reconcile] --> Ledger
```

## Dependencies & Prerequisites

- Integer minor units, never floats
- An idempotency key on every posting
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls saas-and-billing/ledgers-and-accounting/vendored
cat saas-and-billing/ledgers-and-accounting/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

8 resources from the source collection, 4 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Ledgers and financial cores

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [blnkfinance/blnk](https://github.com/blnkfinance/blnk) | Double-entry ledger with balances, wallets, reconciliation, and financial primitives. | `Apache-2.0` | 636 | [`vendored/blnk`](vendored/blnk/) | **In this repo** |
| [formancehq/ledger](https://github.com/formancehq/ledger) | Programmable financial ledger with double-entry accounting, balances, and reconciliation. | `MIT` | 1.5k | [`vendored/formancehq-ledger`](vendored/formancehq-ledger/) | **In this repo** |
| [tigerbeetle/tigerbeetle](https://github.com/tigerbeetle/tigerbeetle) | High-throughput financial accounting database with double-entry transfers and strict consistency. | `Apache-2.0` | 17.7k | [`vendored/tigerbeetle`](vendored/tigerbeetle/) | **In this repo** |
| [ledger/ledger](https://github.com/ledger/ledger) | Command-line double-entry accounting with plain-text journals and powerful reports. | `BSD-3-Clause` | 6.1k | [`vendored/ledger-ledger`](vendored/ledger-ledger/) | **In this repo** |
| [hledgerorg/hledger](https://github.com/hledgerorg/hledger) | Plain-text double-entry accounting with CLI, web UI, and reporting. | `GPL-3.0` | 4.9k | - | Link only (licence); listed as `simonmichael/hledger` |
| [beancount/beancount](https://github.com/beancount/beancount) | Plain-text double-entry bookkeeping with strict validation and querying. | `GPL-2.0` | 6.3k | - | Link only (licence) |
| [firefly-iii/firefly-iii](https://github.com/firefly-iii/firefly-iii) | Personal finance manager with accounts, budgets, transactions, and reports. | `AGPL-3.0` | 25.6k | - | Link only (licence) |
| [Gnucash/gnucash](https://github.com/Gnucash/gnucash) | Desktop double-entry accounting with invoices, reports, and multi-currency support. | `GPL-2.0` | 4.5k | - | Link only (licence) |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
