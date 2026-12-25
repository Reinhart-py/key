# Best Parts: Enterprise Resource Planning (ERP) & Accounting Engines

What to reuse from each project, found by reading its code. 8 projects: 2 adapt, 6 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Post journal entries safely | **aureuserp/aureuserp** [`plugins/webkul/accounts/src/Services/JournalPoster.php:35`](../../commerce/erp/vendored/aureuserp/plugins/webkul/accounts/src/Services/JournalPoster.php#L35) | MIT, repeat-safe and checks balance. | Study simonmichael/hledger for balance checks against statements. |
| Match payments to invoices | **aureuserp/aureuserp** [`plugins/webkul/accounts/src/Services/Reconciler.php:18`](../../commerce/erp/vendored/aureuserp/plugins/webkul/accounts/src/Services/Reconciler.php#L18) | The only permissive one read with partial and multi-currency matching. | Study posnic/pos for one invoice and one payment at a time. |
| Handle exact money in several currencies | **ledger/ledger** [`src/amount.cc:127`](../../saas-and-billing/ledgers-and-accounting/vendored/ledger-ledger/src/amount.cc#L127) | BSD licence and exact fractions, not floats. | In most apps a decimal library is enough. |
| Value stock with FIFO | **ledgersmb/LedgerSMB** [`sql/modules/COGS.sql:144`](https://github.com/ledgersmb/LedgerSMB/blob/0dddea077bcf922e32e845400953b6391e0b26ae/sql/modules/COGS.sql#L144) (upstream) | Short and explains back orders and returns. Reference only. | Study Dolibarr/dolibarr for average cost, or frappe/erpnext for back-dated entries. |

## Every project

### aureuserp/aureuserp

**Adapt** · `MIT` · [local copy](../../commerce/erp/examples/aureuserp/) · [core code](../../commerce/erp/vendored/aureuserp/) · [upstream](https://github.com/aureuserp/aureuserp)

Laravel and Filament ERP with accounting, inventory, sales and HR plugins.

- **Journal posting that is safe to repeat**: [`plugins/webkul/accounts/src/Services/JournalPoster.php:35`](../../commerce/erp/vendored/aureuserp/plugins/webkul/accounts/src/Services/JournalPoster.php#L35) `JournalPoster`. A source type and key make each posting unique, and a clash returns the first entry. Checks balance in both currencies and that accounts belong to the company.
- **Payment and invoice matching**: [`plugins/webkul/accounts/src/Services/Reconciler.php:18`](../../commerce/erp/vendored/aureuserp/plugins/webkul/accounts/src/Services/Reconciler.php#L18) `Reconciler`. Full and partial matching across currencies, exchange-difference entries, and undo.
- **Tax rounding**: [`plugins/webkul/accounts/src/Services/TaxDetailRounder.php:10`](../../commerce/erp/vendored/aureuserp/plugins/webkul/accounts/src/Services/TaxDetailRounder.php#L10) `roundTaxDetails`. Spreads rounding differences over the tax lines so the lines add up to the total.
- **Stock reservation**: [`plugins/webkul/inventories/src/Services/MoveReserver.php:16`](../../commerce/erp/vendored/aureuserp/plugins/webkul/inventories/src/Services/MoveReserver.php#L16) `MoveReserver`. Reserves from earlier linked moves or from stock, with serial numbers and partial quantities.
- Use it to: post journal entries once only; match payments to invoices; reserve stock for orders
- Needs: laravel/framework; filament/filament
- Change: Start with JournalPoster. Replace floats with a decimal type and wrap matching and reservation in transactions with row locks.
- Watch out: The local copy is mostly database migrations and Docker files; the services are not there. Money uses PHP floats. No row lock was seen in the matching or reservation lines read.

### ledger/ledger

**Adapt** · `BSD-3-Clause` · [local copy](../../saas-and-billing/ledgers-and-accounting/vendored/ledger-ledger/) · [upstream](https://github.com/ledger/ledger)

The original plain-text double-entry accounting engine in C++.

- **Entry balancing**: [`src/xact.cc:42`](../../saas-and-billing/ledgers-and-accounting/vendored/ledger-ledger/src/xact.cc#L42) `finalize`. Fills in one blank amount, balances real and virtual postings separately, and works out the price when two commodities are involved.
- **Exact amounts**: [`src/amount.cc:127`](../../saas-and-billing/ledgers-and-accounting/vendored/ledger-ledger/src/amount.cc#L127) `amount_t`. Stores exact fractions with their commodity, refuses to add different commodities, and tracks display precision apart from the value.
- Use it to: store money exactly in many currencies; balance entries with one blank amount
- Needs: GMP; MPFR; Boost
- Change: Link it as a library, or port the balancing rules. The amount type is hard to separate from the commodity pool.
- Watch out: The local copy has no src folder, only bundled libraries, build files and a Python demo, so it cannot be built.

### axelor/axelor-open-suite

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/axelor/axelor-open-suite)

Java ERP on the Axelor platform.

- **Material requirements planning**: [`axelor-supplychain/src/main/java/com/axelor/apps/supplychain/service/MrpServiceImpl.java:301`](https://github.com/axelor/axelor-open-suite/blob/e7cbea53bae88d2540f59a70b09bf0f326f1022e/axelor-supplychain/src/main/java/com/axelor/apps/supplychain/service/MrpServiceImpl.java#L301) (upstream) `checkInsufficientCumulativeQty`. Goes level by level through the product structure, walks each product's running stock by date, proposes an order where it falls below minimum, then recalculates until stable, with a 1,000 round limit.
- Use it to: plan purchases and production from demand
- Needs: Axelor Open Platform
- Change: Learn the level order and running-balance loop; do it in memory rather than per database row.
- Watch out: AGPL. Reloads records and clears the session for every line, so large plans are likely slow.

### Dolibarr/dolibarr

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/Dolibarr/dolibarr)

PHP ERP and CRM for small companies.

- **Line total calculator**: [`htdocs/core/lib/price.lib.php:90`](https://github.com/Dolibarr/dolibarr/blob/c1d11a1fd63a6c5293546920b459f36da36fef47/htdocs/core/lib/price.lib.php#L90) (upstream) `calcul_price_total`. Works from net or gross prices, applies two extra local taxes, and gets VAT by subtracting rounded totals so net plus tax always equals gross.
- **Stock movement with average cost**: [`htdocs/product/stock/class/mouvementstock.class.php:715`](https://github.com/Dolibarr/dolibarr/blob/c1d11a1fd63a6c5293546920b459f36da36fef47/htdocs/product/stock/class/mouvementstock.class.php#L715) (upstream) `calculatePMP`. Changes average cost only on receipts, treats negative stock as zero, and keeps the old cost when a correction would make it meaningless.
- Use it to: calculate line totals with VAT and discounts; keep a weighted average cost
- Change: Copy the subtract-to-get-tax rule and the cost edge cases.
- Watch out: GPL-3.0. Uses floats and a numbered result array. The movement code reads stock then writes the new total, and no row lock was seen, so parallel moves may overwrite each other.

### frappe/erpnext

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/frappe/erpnext)

Full ERP on Frappe with a stock ledger and accounts.

- **Stock ledger replay**: [`erpnext/stock/stock_ledger.py:873`](https://github.com/frappe/erpnext/blob/6d825571800355be9ab2be93eb0bda4f120de24c/erpnext/stock/stock_ledger.py#L873) (upstream) `update_entries_after`. Replays every later entry for an item and warehouse after a back-dated change, follows linked transfers into other warehouses, stops early once balances match the saved ones, and saves progress every 2,000 entries.
- Use it to: revalue stock after a back-dated entry; resume a long recalculation
- Needs: frappe
- Change: Learn the replay, follow and stop-early design before allowing back-dated stock entries.
- Watch out: GPL-3.0. Depends on Frappe throughout; the file is about 3,800 lines and only the replay part was read.

### ledgersmb/LedgerSMB

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/ledgersmb/LedgerSMB)

Accounting system with much of its logic in PostgreSQL functions.

- **FIFO cost on sale**: [`sql/modules/COGS.sql:144`](https://github.com/ledgersmb/LedgerSMB/blob/0dddea077bcf922e32e845400953b6391e0b26ae/sql/modules/COGS.sql#L144) (upstream) `cogs__add_for_ar`. Uses the oldest purchases first and records how much of each is used. The file opens with a clear note on the data model, including sales on back order costed when goods arrive.
- **FIFO reversal**: [`sql/modules/COGS.sql:58`](https://github.com/ledgersmb/LedgerSMB/blob/0dddea077bcf922e32e845400953b6391e0b26ae/sql/modules/COGS.sql#L58) (upstream) `cogs__reverse_ar`. Returned goods first fill back orders, then go back to the most recently used purchases.
- Use it to: calculate FIFO cost of goods sold; handle sales made before stock arrives
- Needs: PostgreSQL
- Change: Learn the allocated column design and write your own functions.
- Watch out: GPL-2.0. No row locks were seen, so parallel sales of one item need care. The authors leave open questions on inventory reports in comments.

### odoo/odoo

**Reference only** · `LGPL-3.0` · link only · [upstream](https://github.com/odoo/odoo)

Large business suite. The stock quant model is the part read here.

- **Reservation picker**: [`addons/stock/models/stock_quant.py:874`](https://github.com/odoo/odoo/blob/897a3d25496a56610668b59838f3470dd1628091/addons/stock/models/stock_quant.py#L874) (upstream) `_get_reserve_quantity`. Handles unit conversion with down-rounding so it never over-reserves, whole-number serials, full packaging, and cancels out negative stock before offering it.
- **Low-contention stock update**: [`addons/stock/models/stock_quant.py:1078`](https://github.com/odoo/odoo/blob/897a3d25496a56610668b59838f3470dd1628091/addons/stock/models/stock_quant.py#L1078) (upstream) `_update_available_quantity`. Tries to lock one matching row and adds a new row if none is free, so parallel moves do not wait. Extra rows are merged later.
- Use it to: reserve stock by lot, package and owner; update stock without blocking other users
- Needs: odoo
- Change: Copy the try-lock or insert idea plus a merge job.
- Watch out: LGPL-3.0; this library lists it as reference only. Tied to the Odoo ORM. The tax and accounting modules were not read.

### simonmichael/hledger

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/hledgerorg/hledger)

Plain-text accounting tool and library in Haskell.

- **Balancing in two passes**: [`hledger-lib/Hledger/Data/Balancing.hs:29`](https://github.com/hledgerorg/hledger/blob/27762728c606ad86c36ab4a553ddd2f32c6f2689/hledger-lib/Hledger/Data/Balancing.hs#L29) (upstream) `journalBalanceTransactions`. Balances simple entries first, then goes by date keeping running balances, so amounts set by a stated balance can be worked out and balance checks run in the right order. Skips the second pass when not needed.
- **Missing amount inference**: [`hledger-lib/Hledger/Data/Balancing.hs:401`](https://github.com/hledgerorg/hledger/blob/27762728c606ad86c36ab4a553ddd2f32c6f2689/hledger-lib/Hledger/Data/Balancing.hs#L401) (upstream) `transactionInferBalancingAmount`. Allows one blank amount per real or virtual group, converts to cost, and gives a clear error otherwise.
- Use it to: check double-entry balance; check running balances against bank statements
- Change: Learn the two-pass design.
- Watch out: GPL-3.0. Haskell, and lot handling makes the code dense.

---
[← Enterprise Resource Planning (ERP) & Accounting Engines](./README.md) · [All best parts](../../BEST-PARTS.md)
