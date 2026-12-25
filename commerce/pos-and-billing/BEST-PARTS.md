# Best Parts: Point of Sale (POS) & India GST Billing

What to reuse from each project, found by reading its code. 2 projects: 2 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Record a payment without charging twice | **posnic/pos** [`api/src/services/invoice-sync.js:275`](https://github.com/Posnic/POS/blob/021afdf0c4d66a3a4486c071b87c4360d6b57486/api/src/services/invoice-sync.js#L275) (upstream) | Request ids and resume after a crash. Reference only. | With SQL, adapt the posting key in aureuserp/aureuserp. |
| Handle returns and store credit | **CRIZA-LABS/crizavoise** [`lib/database/return_service.dart:22`](https://github.com/CRIZA-LABS/crizavoise/blob/ac388830d125ea19069288b096a796a5386fc2f4/lib/database/return_service.dart#L22) (upstream) | Covers all three settlement choices with clear limits. Reference only. | None of the others read here covers returns this fully. |
| Show invoice paid and overdue status | **CRIZA-LABS/crizavoise** [`lib/domain/invoice_calculator.dart:3`](https://github.com/CRIZA-LABS/crizavoise/blob/ac388830d125ea19069288b096a796a5386fc2f4/lib/domain/invoice_calculator.dart#L3) (upstream) | Tiny functions without database code. Reference only. | Study posnic/pos if the sale, not the invoice, holds the money. |

## Every project

### CRIZA-LABS/crizavoise

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/CRIZA-LABS/crizavoise)

Offline desktop billing app in Flutter with SQLite.

- **Returns, credit and refunds**: [`lib/database/return_service.dart:22`](https://github.com/CRIZA-LABS/crizavoise/blob/ac388830d125ea19069288b096a796a5386fc2f4/lib/database/return_service.dart#L22) (upstream) `ReturnService`. A credit note can reduce the invoice, become store credit or be refunded. Any excess over the open balance becomes credit, oldest credit is used first, refunds cannot exceed what is left, and spent notes cannot be voided.
- **Invoice status rules**: [`lib/domain/invoice_calculator.dart:3`](https://github.com/CRIZA-LABS/crizavoise/blob/ac388830d125ea19069288b096a796a5386fc2f4/lib/domain/invoice_calculator.dart#L3) (upstream) `InvoiceCalculator`. Small functions for balance, paid state and days overdue, with a half-cent tolerance and date-only comparison.
- Use it to: handle credit notes, refunds and store credit; work out invoice paid and overdue status
- Needs: sqflite
- Change: Copy the settlement rules, and put the note, settlement and restock in one transaction.
- Watch out: AGPL. The note is saved first and settlement and stock run after, so a crash between them leaves the books incomplete. Money is stored as doubles.

### posnic/pos

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/Posnic/POS)

Offline-first POS and billing app with a Node and MongoDB API.

- **Repeatable invoice payment**: [`api/src/services/invoice-sync.js:275`](https://github.com/Posnic/POS/blob/021afdf0c4d66a3a4486c071b87c4360d6b57486/api/src/services/invoice-sync.js#L275) (upstream) `recordPayment`. Each payment has a request id. The sale is updated only if its balance is unchanged, then ledger rows are written with fixed ids, so a crash can be resumed without charging twice. An unfinished payment is completed before a new one starts.
- **One place for payment status**: [`api/src/services/invoice-sync.js:48`](https://github.com/Posnic/POS/blob/021afdf0c4d66a3a4486c071b87c4360d6b57486/api/src/services/invoice-sync.js#L48) (upstream) `snapshotFromSale`. Reads paid, part paid and unpaid from the sale and copies it to the invoice, so only the sale holds the money. Parked carts are ignored.
- Use it to: record invoice payments once only; keep invoice, sale and customer ledger in step
- Needs: mongodb
- Change: Copy the claim, finish, resume pattern. In SQL a transaction makes it much shorter.
- Watch out: AGPL. Amounts are floats rounded to 2 places, even though currencies may use other digits. sale.repository.js is about 600 KB. I did not read the offline sync code.

---
[← Point of Sale (POS) & India GST Billing](./README.md) · [All best parts](../../BEST-PARTS.md)
